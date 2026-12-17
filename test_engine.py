import unittest
from pathlib import Path
from engine import read,search,route,quiz,grade
rows=read(Path(__file__).with_name('Networks.pdf').read_bytes())
items=quiz(rows,seed=1)
class Study(unittest.TestCase):
    def test_pdf(self): self.assertEqual([p for p,_ in rows],[1]*4+[2]*4)
    def test_lookup(self):
        for p,t in rows:
            self.assertEqual(search(rows,'What is '+t.split(' is ')[0]+'?')[0],(p,t))
    def test_absent(self): self.assertFalse(search(rows,'What is photosynthesis?'))
    def test_router(self):
        self.assertEqual(list(map(route,['What is DNS?','Make a quiz','Review mistakes'])),['Search','Quiz','Review'])
    def test_options(self):
        self.assertEqual(len(items),3)
        for d,o,t,p,s in items:
            self.assertEqual(len(set(o)),4)
            self.assertIn(t,o)
    def test_full(self): self.assertEqual(grade(items,[x[2] for x in items]),(3,[]))
    def test_missing(self): self.assertRaises(ValueError,grade,items,[None]*3)
    def test_retry(self):
        score,miss=grade(items,['Bandwidth','TCP','Circuit switching'])
        self.assertEqual(score,2)
        self.assertEqual(quiz(rows,[x[2].lower() for x in miss],2)[0][2],'Latency')
    def test_short(self): self.assertRaises(ValueError,quiz,rows[:2])
if __name__=='__main__':unittest.main()
