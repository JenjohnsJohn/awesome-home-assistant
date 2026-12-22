import unittest, app
class Tests(unittest.TestCase):
    def test_latest_state(self):
        events=[{"entity_id":"light.desk","state":"off"},{"entity_id":"light.desk","state":"on"}]
        self.assertEqual(app.current(events),{"light.desk":"on"})
        with self.assertRaises(ValueError): app.current([{"entity_id":"desk","state":"on"}])
if __name__=="__main__": unittest.main()
