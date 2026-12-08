import json
import unittest
import pandas as pd
from scripts.preparar import summarize

class IndicatorTests(unittest.TestCase):
    def test_no_valid_dates_is_serializable_and_unknown(self):
        frame = pd.DataFrame({'atraso': [0], 'compra': [pd.NaT], 'postagem': [pd.NaT], 'entrega': [pd.NaT]})
        result = summarize(frame)
        self.assertEqual(result['etapas_validas'], 0)
        for key in ('atraso_mediano', 'compra_postagem', 'postagem_entrega'):
            self.assertIsNone(result[key])
        json.dumps(result, allow_nan=False)

    def test_valid_dates_preserve_medians(self):
        frame = pd.DataFrame({'atraso':[1], 'compra':pd.to_datetime(['2025-01-01']), 'postagem':pd.to_datetime(['2025-01-02']), 'entrega':pd.to_datetime(['2025-01-04'])})
        result=summarize(frame)
        self.assertEqual(result['compra_postagem'],1.)
        self.assertEqual(result['postagem_entrega'],2.)
        self.assertEqual(result['atraso_mediano'],1.)
