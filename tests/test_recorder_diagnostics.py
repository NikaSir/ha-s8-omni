"""Model entity-state changes using the real coordinator and lightweight HA stubs.

This checks the integration's publication contract, not HA Recorder SQL rows.
"""
from __future__ import annotations

import asyncio
import ast
from collections import deque
from datetime import datetime, timedelta, timezone
import logging
from pathlib import Path
from types import SimpleNamespace
import unittest


COMPONENT = Path(__file__).resolve().parents[1] / "custom_components/s8_omni"
CONSTANTS = {}
exec((COMPONENT / "const.py").read_text(encoding="utf-8"), CONSTANTS)


class Clock(datetime):
    instant = datetime(2026, 1, 1, tzinfo=timezone.utc)

    @classmethod
    def now(cls, tz=None):
        return cls.instant.astimezone(tz) if tz else cls.instant.replace(tzinfo=None)


class StubOmniEntity:
    def __init__(self, coordinator, key):
        self.coordinator = coordinator
        self.key = key


class StubHAEntity:
    _unrecorded_attributes = frozenset()


class StubCoordinator:
    def __init__(self, hass, logger, *, name, update_interval):
        self.hass = hass
        self.update_interval = update_interval


class StubStore:
    def __init__(self, *args):
        pass

    async def async_load(self):
        return None

    async def async_save(self, data):
        pass


class StubHass:
    async def async_add_executor_job(self, callback, *args):
        return callback(*args)


class UpdateFailed(Exception):
    pass


def load_class(filename, class_name, **extra_namespace):
    path = COMPONENT / filename
    module = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    entity_class = next(
        node for node in module.body
        if isinstance(node, ast.ClassDef) and node.name == class_name
    )
    namespace = {
        **CONSTANTS,
        "S8OmniEntity": StubOmniEntity,
        "BinarySensorEntity": StubHAEntity,
        "SensorEntity": StubHAEntity,
        "BinarySensorDeviceClass": SimpleNamespace(CONNECTIVITY="connectivity"),
        "SensorDeviceClass": SimpleNamespace(TIMESTAMP="timestamp", DURATION="duration"),
        "EntityCategory": SimpleNamespace(DIAGNOSTIC="diagnostic"),
        "UnitOfTime": SimpleNamespace(SECONDS="s"),
        **extra_namespace,
    }
    exec(compile(ast.Module(body=[entity_class], type_ignores=[]), str(path), "exec"), namespace)
    return namespace[class_name]


Connection = load_class("binary_sensor.py", "S8LocalConnectionBinary")
LastTelemetry = load_class("sensor.py", "S8LastTelemetrySensor")
TelemetryAge = load_class("sensor.py", "S8TelemetryAgeSensor")
Coordinator = load_class(
    "coordinator.py", "S8OmniCoordinator",
    DataUpdateCoordinator=StubCoordinator, Store=StubStore, UpdateFailed=UpdateFailed,
    datetime=Clock, timedelta=timedelta, timezone=timezone,
    asyncio=asyncio, deque=deque,
    tinytuya=SimpleNamespace(Device=lambda **kwargs: SimpleNamespace()),
    _LOGGER=logging.getLogger(__name__), TRACE_DPS=(), TRACE_DP_NAMES={},
)


def recorded_attributes(entity):
    return {
        key: value
        for key, value in entity.extra_state_attributes.items()
        if key not in entity._unrecorded_attributes
    }


class RecorderDiagnosticsTests(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        self.start = datetime(2026, 1, 1, tzinfo=timezone.utc)
        Clock.instant = self.start
        self.coordinator = Coordinator(StubHass(), SimpleNamespace(
            data={"host": "test", "device_id": "test", "local_key": "test"},
            options={}, entry_id="test",
        ))
        self.data = {CONSTANTS["DP_BATTERY"]: 100}
        self.coordinator._read_sync = lambda: self.data.copy()
        self.connection = Connection(self.coordinator)
        self.timestamp = LastTelemetry(self.coordinator)
        self.age = TelemetryAge(self.coordinator)

    async def poll(self, seconds):
        Clock.instant = self.start + timedelta(seconds=seconds)
        return await self.coordinator._async_update_data()

    async def fail(self, seconds):
        def read_failed():
            raise OSError("test read failure")

        old = self.coordinator._read_sync
        self.coordinator._read_sync = read_failed
        try:
            with self.assertRaises(UpdateFailed):
                await self.poll(seconds)
        finally:
            self.coordinator._read_sync = old

    def assert_published(self, seconds):
        expected = self.start + timedelta(seconds=seconds)
        self.assertEqual(self.timestamp.native_value, expected)
        self.assertEqual(self.connection.extra_state_attributes["last_successful_update"], expected.isoformat())

    async def test_only_duplicate_timestamp_is_unrecorded(self):
        self.assertEqual(self.connection._unrecorded_attributes, frozenset({"last_successful_update"}))
        self.assertEqual(set(recorded_attributes(self.connection)), {
            "channel", "poll_state", "telemetry_status", "has_successful_snapshot",
            "scan_interval_seconds", "stale_after_seconds", "timestamp_publish_interval_seconds",
        })

    async def test_healthy_day_has_1440_samples_per_entity_not_17280(self):
        self.assertEqual(self.coordinator.update_interval, timedelta(seconds=5))
        self.assertEqual(self.coordinator.stale_after_seconds, 15)
        self.assertEqual(self.timestamp.extra_state_attributes["timestamp_publish_interval_seconds"], 60)
        connection_changes = timestamps = 0
        old_connection = old_timestamp = None
        for seconds in range(0, 24 * 3600, 5):
            if seconds == 5:
                self.data[CONSTANTS["DP_BATTERY"]] = 99
            result = await self.poll(seconds)
            self.assertEqual(result, self.data)
            self.assertEqual(self.coordinator.last_successful_update, Clock.instant)
            self.assertTrue(self.connection.is_on)
            self.assertTrue(self.timestamp.available)
            self.assertEqual(self.age.native_value, 0)
            self.assertEqual(self.age.extra_state_attributes["telemetry_status"], "current")
            self.assert_published(seconds // 60 * 60)
            connection = (self.connection.is_on, self.connection.extra_state_attributes)
            timestamp = self.timestamp.native_value
            connection_changes += connection != old_connection
            timestamps += timestamp != old_timestamp
            old_connection, old_timestamp = connection, timestamp
        self.assertEqual(connection_changes, 1440)
        self.assertEqual(timestamps, 1440)

    async def test_no_data_failure_and_recovery_publish_immediately(self):
        self.assertTrue(self.connection.available)
        self.assertIsNone(self.connection.is_on)
        self.assertFalse(self.timestamp.available)
        self.assertFalse(self.age.available)
        await self.fail(0)
        self.assertFalse(self.connection.is_on)
        self.assertEqual(self.coordinator.telemetry_status, "no_data")
        self.assertIsNone(self.timestamp.native_value)

        await self.poll(5)
        self.assertTrue(self.connection.is_on)
        self.assert_published(5)
        await self.poll(10)
        self.assert_published(5)

        await self.fail(15)
        self.assertTrue(self.connection.available)
        self.assertFalse(self.connection.is_on)
        self.assertEqual(self.coordinator.telemetry_status, "stale")
        self.assertEqual(self.age.native_value, 5)
        self.assert_published(10)
        await self.fail(20)
        self.assertEqual(self.age.native_value, 10)
        self.assert_published(10)

        await self.poll(25)
        self.assertTrue(self.connection.is_on)
        self.assertEqual(self.age.native_value, 0)
        self.assertEqual(self.coordinator.telemetry_status, "current")
        self.assert_published(25)
        await self.poll(30)
        self.assert_published(25)
        await self.poll(85)
        self.assert_published(85)

    async def test_real_age_and_stale_threshold_not_sample_age(self):
        await self.poll(0)
        await self.poll(40)
        # A long gap already triggered immediate publication at t=40.
        self.assert_published(40)
        for seconds in (45, 50, 55, 60):
            await self.poll(seconds)
            self.assert_published(40)
        Clock.instant = self.start + timedelta(seconds=75)
        self.assertEqual(self.age.native_value, 15)
        self.assertEqual(self.coordinator.telemetry_status, "current")
        Clock.instant += timedelta(seconds=1)
        self.assertEqual(self.age.native_value, 16)
        self.assertEqual(self.coordinator.telemetry_status, "stale")
        # A recovery after stale telemetry publishes even within the minute.
        await self.poll(77)
        self.assert_published(77)

    async def test_clock_correction_and_command_readback_are_not_throttled(self):
        await self.poll(0)
        Clock.instant = self.start + timedelta(seconds=1)
        await self.coordinator._async_accept_successful_data(self.data)
        self.assertEqual(self.coordinator.last_successful_update, Clock.instant)
        self.assert_published(0)
        await self.poll(-1)
        self.assert_published(-1)


if __name__ == "__main__":
    unittest.main()
