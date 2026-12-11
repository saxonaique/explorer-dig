import unittest
from constitution import ConstitutionConfig, ConstitutiveField


class TestConstitutiveField(unittest.TestCase):
    def test_reproducibility(self):
        cfg = ConstitutionConfig(seed=17)
        a, b = ConstitutiveField(cfg), ConstitutiveField(ConstitutionConfig(seed=17))
        a.run(20)
        b.run(20)
        self.assertEqual(a.birth_history, b.birth_history)
        self.assertEqual(a.observe(), b.observe())

    def test_new_entities_have_novel_configurations(self):
        f = ConstitutiveField(ConstitutionConfig(seed=42))
        initial = {cell.information for cell in f.cells.values()}
        f.run(10)
        for record in f.birth_history:
            self.assertNotIn(tuple(record["information"]), initial)
            initial.add(tuple(record["information"]))
        self.assertEqual(len(f.cells), 24 + len(f.birth_history))

    def test_new_cells_can_be_reused(self):
        f = ConstitutiveField(ConstitutionConfig(
            seed=42, interaction_radius=0.35, interaction_probability=1.0,
            max_births_per_step=12, max_cells=500
        ))
        f.run(25)
        self.assertGreater(f.observe()["born_cells_reused_as_parents"], 0)
        self.assertGreater(f.max_birth_depth(), 1)

    def test_spatial_and_population_bounds(self):
        f = ConstitutiveField(ConstitutionConfig(max_cells=40, max_births_per_step=4))
        f.run(100)
        self.assertLessEqual(len(f.cells), 40)
        for cell in f.cells.values():
            self.assertTrue(0 <= cell.x < 1)
            self.assertTrue(0 <= cell.y < 1)


if __name__ == "__main__":
    unittest.main()
