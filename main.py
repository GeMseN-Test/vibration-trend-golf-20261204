import os,json
d=json.load(open(os.environ.get('MAKEFUN_INPUT_DIR','/input')+'/'+os.listdir(os.environ.get('MAKEFUN_INPUT_DIR','/input'))[0]))
o=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
n=os.listdir(os.environ.get('MAKEFUN_INPUT_DIR','/input'))[0][:-3]+'.out'
json.dump({'label':'no_change','onset_time':None},open(o+'/'+n,'w'))
