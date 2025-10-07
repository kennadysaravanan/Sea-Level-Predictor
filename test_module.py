import unittest
import sea_level_predictor
import matplotlib as mpl


class TestSeaLevelPredictor(unittest.TestCase):

    def setUp(self):
        self.ax = sea_level_predictor.draw_plot()

    def test_plot_title(self):
        actual = self.ax.get_title()
        expected = "Rise in Sea Level"
        self.assertEqual(actual, expected, "Expected title to be 'Rise in Sea Level'")

    def test_plot_xlabel(self):
        actual = self.ax.get_xlabel()
        expected = "Year"
        self.assertEqual(actual, expected, "Expected xlabel to be 'Year'")

    def test_plot_ylabel(self):
        actual = self.ax.get_ylabel()
        expected = "Sea Level (inches)"
        self.assertEqual(actual, expected, "Expected ylabel to be 'Sea Level (inches)'")

    def test_plot_data_points(self):
        actual = len(self.ax.get_lines()[0].get_xdata())
        expected = 171  # 1880 to 2050
        self.assertEqual(actual, expected, "Expected line to have data from 1880 to 2050")

    def test_plot_data_points_recent(self):
        actual = len(self.ax.get_lines()[1].get_xdata())
        expected = 51  # 2000 to 2050
        self.assertEqual(actual, expected, "Expected recent line to have data from 2000 to 2050")


if __name__ == "__main__":
    unittest.main()
