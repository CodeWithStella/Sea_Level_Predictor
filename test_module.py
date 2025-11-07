import unittest
import sea_level_predictor
import matplotlib as mpl

class SeaLevelPredictorTestCase(unittest.TestCase):
    def test_plot_title(self):
        ax = sea_level_predictor.draw_plot()
        self.assertEqual(ax.get_title(), "Rise in Sea Level")

    def test_plot_labels(self):
        ax = sea_level_predictor.draw_plot()
        self.assertEqual(ax.get_xlabel(), "Year")
        self.assertEqual(ax.get_ylabel(), "Sea Level (inches)")

if __name__ == "__main__":
    unittest.main()
