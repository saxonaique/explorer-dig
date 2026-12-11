import unittest
import numpy as np
from field import FieldConfig, InformationalField


class TestInformationalField(unittest.TestCase):
    def test_cells_have_individual_state_memory_entropy(self):
        f = InformationalField(FieldConfig(rows=5, cols=7))
        self.assertEqual(f.state.shape, (5, 7))
        self.assertEqual(f.memory.shape, (5, 7))
        self.assertEqual(f.entropy.shape, (5, 7))

    def test_reproducible_with_same_seed(self):
        a = InformationalField(FieldConfig(seed=19))
        b = InformationalField(FieldConfig(seed=19))
        a.run(25, 5)
        b.run(25, 5)
        np.testing.assert_allclose(a.state, b.state)
        np.testing.assert_allclose(a.memory, b.memory)
        np.testing.assert_allclose(a.entropy, b.entropy)

    def test_field_changes_and_records_windows(self):
        f = InformationalField(FieldConfig(seed=7))
        before = f.state.copy()
        windows = f.run(23, 10)
        self.assertEqual(len(windows), 3)
        self.assertFalse(np.allclose(before, f.state))
        self.assertEqual(f.step_count, 23)

    def test_entropy_and_state_remain_bounded(self):
        f = InformationalField(FieldConfig(seed=42))
        f.run(300, 50)
        self.assertTrue(np.all((f.state >= -1) & (f.state <= 1)))
        self.assertTrue(np.all((f.entropy >= 0) & (f.entropy <= 1)))


if __name__ == "__main__":
    unittest.main()
