import argparse,json
from pathlib import Path
from analysis import sales,transactions,multivariate,time_series
BASE=Path(__file__).resolve().parent
def run(data=BASE/'data',out=BASE/'visualizations'):
    results={}
    for module in [sales,transactions,multivariate,time_series]:
        name=module.__name__.split('.')[-1]; dest=Path(out)/name; dest.mkdir(parents=True,exist_ok=True)
        results[name]=module.run(data,dest)
    return results
if __name__=='__main__':
    parser=argparse.ArgumentParser(); parser.add_argument('--data',type=Path,default=BASE/'data'); parser.add_argument('--out',type=Path,default=BASE/'visualizations'); args=parser.parse_args()
    results=run(args.data,args.out); (BASE/'docs'/'results.json').write_text(json.dumps(results,indent=2)); print(json.dumps(results,indent=2))
