"""Tests del hook que obliga a revisar si hay algo que guardar.

    python .claude/engram/test_revisar_guardado.py
"""
import json
import os
import subprocess
import sys
import tempfile
import unittest

HOOK = os.path.join(os.path.dirname(os.path.abspath(__file__)), "revisar_guardado.py")

PERSONA = {"type": "user", "origin": {"kind": "human"}, "message": {"content": [{"type": "text", "text": "hola"}]}}
RESULTADO = {"type": "user", "message": {"content": [{"type": "tool_result", "content": "ok"}]}}
META = {"type": "user", "isMeta": True, "message": {"content": [{"type": "text", "text": "skill"}]}}
TEXTO = {"type": "assistant", "message": {"content": [{"type": "text", "text": "respuesta"}]}}


def usa(nombre):
    return {"type": "assistant", "message": {"content": [{"type": "tool_use", "name": nombre}]}}


GUARDA = usa("mcp__engram__mem_save")


class Hook(unittest.TestCase):
    def ejecutar(self, lineas, **datos):
        with tempfile.TemporaryDirectory() as carpeta:
            ruta = os.path.join(carpeta, "t.jsonl")
            with open(ruta, "w", encoding="utf-8") as f:
                f.writelines(json.dumps(x) + "\n" for x in lineas)
            return self.lanzar(json.dumps({"transcript_path": ruta, **datos}))

    def lanzar(self, entrada):
        r = subprocess.run([sys.executable, HOOK], input=entrada.encode("utf-8"), capture_output=True)
        self.assertEqual(r.returncode, 0)
        return json.loads(r.stdout.decode("utf-8")) if r.stdout.strip() else None

    def test_pide_revision_si_no_se_guardo(self):
        salida = self.ejecutar([PERSONA, usa("Grep"), RESULTADO, TEXTO])
        self.assertEqual(salida["decision"], "block")
        self.assertIn("mem_save", salida["reason"])

    def test_calla_si_ya_se_guardo(self):
        self.assertIsNone(self.ejecutar([PERSONA, GUARDA, RESULTADO, META, TEXTO]))

    def test_buscar_no_cuenta_como_guardar(self):
        self.assertIsNotNone(self.ejecutar([PERSONA, usa("mcp__engram__mem_search"), RESULTADO, TEXTO]))

    def test_lo_guardado_en_el_turno_anterior_no_cuenta(self):
        self.assertIsNotNone(self.ejecutar([PERSONA, GUARDA, RESULTADO, TEXTO, PERSONA, TEXTO]))

    def test_mensaje_sin_origen(self):
        sin_origen = {"type": "user", "message": {"content": "hola"}}
        self.assertIsNotNone(self.ejecutar([PERSONA, GUARDA, RESULTADO, TEXTO, sin_origen, TEXTO]))

    def test_no_entra_en_bucle(self):
        self.assertIsNone(self.ejecutar([PERSONA, TEXTO], stop_hook_active=True))

    def test_ante_un_error_deja_terminar(self):
        self.assertIsNone(self.lanzar("esto no es json"))
        self.assertIsNone(self.lanzar('{"transcript_path": "no-existe.jsonl"}'))


if __name__ == "__main__":
    unittest.main(verbosity=2)
