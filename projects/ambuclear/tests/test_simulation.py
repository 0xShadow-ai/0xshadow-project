import unittest

from ambuclear.simulation import (
    Event,
    breaker_should_retract,
    drone_eta_seconds,
    handle,
)


class TestDroneEta(unittest.TestCase):
    def test_zero_distance(self):
        self.assertEqual(drone_eta_seconds(0), 0)

    def test_eta_scales_with_distance(self):
        self.assertAlmostEqual(drone_eta_seconds(97.0), 3600.0)

    def test_negative_distance_rejected(self):
        with self.assertRaises(ValueError):
            drone_eta_seconds(-1)


class TestBreakerVerification(unittest.TestCase):
    def test_verified_ambulance_retracts(self):
        event = Event("ambulance", verified_signal=True, camera_confirms=True)
        self.assertTrue(breaker_should_retract(event))
        self.assertTrue(any("retracts flat" in line for line in handle(event)))

    def test_signal_without_camera_does_not_retract(self):
        event = Event("ambulance", verified_signal=True, camera_confirms=False)
        self.assertFalse(breaker_should_retract(event))

    def test_camera_without_signal_does_not_retract(self):
        event = Event("ambulance", verified_signal=False, camera_confirms=True)
        self.assertFalse(breaker_should_retract(event))

    def test_private_car_never_retracts(self):
        event = Event("private_car", verified_signal=True, camera_confirms=True)
        self.assertFalse(breaker_should_retract(event))


class TestFailSafeAndDispatch(unittest.TestCase):
    def test_power_failure_fails_flat(self):
        log = handle(Event("power_failure"))
        self.assertTrue(any("FAIL-SAFE stays FLAT" in line for line in log))

    def test_crash_dispatches_and_pre_alerts(self):
        log = handle(Event("crash", distance_km=4.5))
        joined = "\n".join(log)
        self.assertIn("Drone Doctor launches", joined)
        self.assertIn("hospital pre-alert", joined)

    def test_unknown_event_ignored(self):
        log = handle(Event("meteor"))
        self.assertEqual(len(log), 1)
        self.assertIn("ignored", log[0])


if __name__ == "__main__":
    unittest.main()
