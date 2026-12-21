from post import *
import time
while True:
 log=Path('batch.log').read_text().strip().splitlines()[-1]
 stopped=' Exit ' in log
 lines=['# RTD03 · 三维全反应器','',str(datetime.datetime.now().replace(microsecond=0)), '',log,'']
 for n,label in [('empty','空管'),('smx','SMX')]:
  p=Path('G'+n)
  if not p.exists():lines.append('- '+label+' 等待前一组完成');continue
  try:
   m=analyze(n)
   t=m['time_s']
   lines.append(f"- {label}  {t:.2f} / 900 s （{t/9:.2f}%），出口 F = {m['F']:.6g}，全程浓度比范围 {m['minimum']:.4g} 至 {m['maximum']:.7g}，最大流量相对误差 {m['max_flow_error']:.3g}")
   if m['minimum']<-.005 or m['maximum']>1.005 or m['max_flow_error']>.001:lines.append('  - 超出短测筛选范围，需复核。')
  except Exception as e:lines.append('- '+label+' 正在同步 '+str(e))
 lines+=['','物理时间单位为秒。Exit 0 表示正常结束，其他退出码请检查 batch.log。']
 try:
  (out/'progress.tmp').write_text('\n'.join(lines))
  (out/'progress.tmp').replace(out/'progress.md')
 except OSError:pass
 if stopped:break
 time.sleep(60)
