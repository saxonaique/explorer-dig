import unittest
from spatial_field import SpatialConfig, SpatialInformationalField


class SpatialFieldTests(unittest.TestCase):
    def test_reproducible_run(self):
        cfg = SpatialConfig(steps=80, seed=7)
        a = SpatialInformationalField(cfg)
        b = SpatialInformationalField(cfg)
        self.assertEqual(a.run(), b.run())
        self.assertEqual(a.positions.tolist(), b.positions.tolist())

    def test_positions_stay_in_periodic_domain(self):
        field = SpatialInformationalField(SpatialConfig(steps=50, seed=3))
        field.run()
        self.assertTrue((field.positions >= 0).all())
        self.assertTrue((field.positions < 1).all())

    def test_population_and_states_remain_aligned(self):
        field = SpatialInformationalField(SpatialConfig(steps=100, seed=42))
        field.run()
        self.assertEqual(len(field.positions), len(field.states))
        self.assertEqual(len(field.states), len(field.energy))

    def test_cluster_sizes_cover_population(self):
        field = SpatialInformationalField(SpatialConfig(steps=100, seed=21))
        field.run()
        self.assertEqual(sum(field.cluster_sizes()), len(field.positions))

    def test_invalid_capacity_rejected(self):
        with self.assertRaises(ValueError):
            SpatialInformationalField(SpatialConfig(initial_cells=20, max_cells=10))


if __name__ == "__main__":
    unittest.main()
