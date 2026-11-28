# Lee tts/guion*.json ([{"id","voz","texto","speaker"?, "length_scale"?}]) y genera tts/out/<guion>/<id>.wav con Piper
import json, glob, os, subprocess
for g in sorted(glob.glob("tts/guion*.json")):
    name = os.path.splitext(os.path.basename(g))[0]
    out = f"tts/out/{name}"
    os.makedirs(out, exist_ok=True)
    for l in json.load(open(g, encoding="utf-8")):
        dest = f"{out}/{l['id']}.wav"
        cmd = ["python", "-m", "piper", "-m", f"voces/{l['voz']}.onnx", "-f", dest,
               "--length-scale", str(l.get("length_scale", 1.0)), "--sentence-silence", "0.25"]
        if "speaker" in l:
            cmd += ["--speaker", str(l["speaker"])]
        subprocess.run(cmd, input=l["texto"].encode("utf-8"), check=True)
        print(dest)
