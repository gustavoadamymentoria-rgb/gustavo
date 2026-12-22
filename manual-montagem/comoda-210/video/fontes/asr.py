import sys,wave,json
B='/tmp/claude-0/s/768570697043/scratchpad/vid/'
sys.path.insert(0,B+'asr/py')
import sherpa_onnx,numpy as np
M=B+'asr/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8/'
r=sherpa_onnx.OfflineRecognizer.from_transducer(encoder=M+'encoder.int8.onnx',decoder=M+'decoder.int8.onnx',joiner=M+'joiner.int8.onnx',tokens=M+'tokens.txt',model_type='nemo_transducer',num_threads=4)
w=wave.open(B+'voz16.wav');a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype('f4')/32768
s=r.create_stream();s.accept_waveform(16000,a);r.decode_stream(s)
print(s.result.text);W=[]
for t,x in zip(s.result.timestamps,s.result.tokens):
    if x.startswith(' ') or not W: W.append([round(t,2),x.strip()])
    else: W[-1][1]+=x
json.dump(W,open(B+'words.json','w'),ensure_ascii=False)
print(' '.join(f'{t}:{x}' for t,x in W))
