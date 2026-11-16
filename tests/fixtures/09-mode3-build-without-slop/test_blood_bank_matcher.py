from datetime import date
import unittest
from blood_bank_matcher import (
    BloodUnit,
    IncompatibleBloodTypeError,
    UnitUnavailableError,
    is_rbc_compatible,
    render_unit_badge_html,
    reserve_blood_unit,
)


class TestBloodBankMatcher(unittest.TestCase):
    def setUp(self):
        self.today = date(2026, 11, 16)
        self.valid_unit = BloodUnit(
            unit_id="UNIT-4001",
            blood_type="O-",
            volume_ml=300,
            expires_on=date(2026, 11, 30),
        )

    def test_rejects_float_or_non_positive_volume_ml(self):
        with self.assertRaises(ValueError):
            BloodUnit(unit_id="U-1", blood_type="O+", volume_ml=300.5, expires_on=self.today)  # type: ignore[arg-type]
        with self.assertRaises(ValueError):
            BloodUnit(unit_id="U-1", blood_type="O+", volume_ml=0, expires_on=self.today)
        with self.assertRaises(ValueError):
            BloodUnit(unit_id="U-1", blood_type="O+", volume_ml=-250, expires_on=self.today)

    def test_rbc_compatibility_matrix(self):
        self.assertTrue(is_rbc_compatible("O-", "A+"))
        self.assertTrue(is_rbc_compatible("A-", "AB+"))
        self.assertFalse(is_rbc_compatible("A+", "O+"))
        self.assertFalse(is_rbc_compatible("B-", "A-"))
        self.assertFalse(is_rbc_compatible("O+", "O-"))

    def test_reserve_compatible_available_unit_succeeds(self):
        reserved = reserve_blood_unit(
            self.valid_unit,
            patient_id="PT-8821",
            recipient_blood_type="A-",
            clinician_id="MD-204",
            as_of_date=self.today,
            min_volume_ml=250,
        )
        self.assertEqual(reserved.status, "RESERVED")
        self.assertEqual(reserved.reserved_for_patient_id, "PT-8821")
        self.assertEqual(reserved.reserved_by_clinician_id, "MD-204")
        self.assertEqual(reserved.volume_ml, 300)

    def test_reserve_rejects_incompatible_blood_type(self):
        donor_a_pos = BloodUnit(
            unit_id="UNIT-4002",
            blood_type="A+",
            volume_ml=300,
            expires_on=date(2026, 11, 30),
        )
        with self.assertRaises(IncompatibleBloodTypeError):
            reserve_blood_unit(
                donor_a_pos,
                patient_id="PT-8821",
                recipient_blood_type="O+",
                clinician_id="MD-204",
                as_of_date=self.today,
            )

    def test_reserve_rejects_expired_unit(self):
        expired_unit = BloodUnit(
            unit_id="UNIT-OLD",
            blood_type="O-",
            volume_ml=300,
            expires_on=date(2026, 11, 15),
        )
        with self.assertRaises(UnitUnavailableError):
            reserve_blood_unit(
                expired_unit,
                patient_id="PT-8821",
                recipient_blood_type="O-",
                clinician_id="MD-204",
                as_of_date=self.today,
            )

    def test_reserve_rejects_already_reserved_unit_or_low_volume(self):
        reserved_once = reserve_blood_unit(
            self.valid_unit,
            patient_id="PT-111",
            recipient_blood_type="O-",
            clinician_id="MD-1",
            as_of_date=self.today,
        )
        with self.assertRaises(UnitUnavailableError):
            reserve_blood_unit(
                reserved_once,
                patient_id="PT-222",
                recipient_blood_type="O-",
                clinician_id="MD-2",
                as_of_date=self.today,
            )
        with self.assertRaises(UnitUnavailableError):
            reserve_blood_unit(
                self.valid_unit,
                patient_id="PT-111",
                recipient_blood_type="O-",
                clinician_id="MD-1",
                as_of_date=self.today,
                min_volume_ml=350,
            )

    def test_render_unit_badge_escapes_xss_and_excludes_vanity_slop(self):
        reserved = reserve_blood_unit(
            BloodUnit(
                unit_id='U-1"><script>alert(1)</script>',
                blood_type="AB+",
                volume_ml=280,
                expires_on=date(2026, 11, 30),
            ),
            patient_id="<img src=x onerror=alert(2)>",
            recipient_blood_type="AB+",
            clinician_id="MD-9",
            as_of_date=self.today,
        )
        badge_html = render_unit_badge_html(reserved, as_of_date=self.today)
        self.assertNotIn("<script>", badge_html)
        self.assertNotIn("<img src=x", badge_html)
        self.assertIn("&lt;script&gt;", badge_html)
        self.assertIn("[RESERVED]", badge_html)
        self.assertIn("280 mL", badge_html)
        self.assertNotIn("Synergy", badge_html)


if __name__ == "__main__":
    unittest.main()
