from diskcache import Cache
import polars as pl
import pandas as pd
from pathlib import Path


metaFile = Path('./archive/EnbridgeMetadata.csv')
pipesFile = Path('./archive/PipeConfigs.csv')
metersFile = Path('./archive/MeterConfigs.parquet')


cache = Cache('./caching')

def readFile(path: Path) -> pl.DataFrame:
    return pl.from_pandas(pd.read_csv(path))


class MetaCache():

    def __init__(self):

        if('meta' in cache.iterkeys()):
            self._meta = cache.get('meta')
        else:
            self._meta = readFile(metaFile)
            cache.set('meta', self._meta)


    def __call__(self, df:pl.DataFrame | pd.DataFrame | None = None) -> pl.DataFrame:

        if df is not None:

            if isinstance(df,pd.DataFrame):
                cache.set('meta', pl.from_pandas(df))
            else:
                cache.set('meta', df)

            print("meta cache updated")
            
            self._meta = cache.get('meta')

        return self._meta # type: ignore
    

class PipesCache():

    def __init__(self):

        if('pipes' in cache.iterkeys()):
            self._pipes = cache.get('pipes')
        else:
            self._pipes =  readFile(pipesFile)
            cache.set('pipes',self._pipes)

    def __call__(self, df:pl.DataFrame | pd.DataFrame | None = None) -> pl.DataFrame:

        if df is not None:

            if isinstance(df,pd.DataFrame):
                cache.set('pipes', pl.from_pandas(df))
            else:
                cache.set('pipes', df)

            print("pipes cache updated")
            
            self._meta = cache.get('pipes')

        return self._pipes # type: ignore


class MetersCache():

    def __init__(self):

        if('meters' in cache.iterkeys()):
            self._meters = cache.get('meters')
        else:
            self._meters =  pl.read_parquet(metersFile)
            cache.set('meters',self._meters)

    def __call__(self, df:pl.DataFrame | pd.DataFrame | None = None) -> pl.DataFrame:

        if df is not None:

            if isinstance(df,pd.DataFrame):
                cache.set('meters', pl.from_pandas(df))
            else:
                cache.set('meters', df)

            print("meters cache updated")
            
            self._meta = cache.get('meters')

        return self._meters # type: ignore


meta = MetaCache()
pipes=PipesCache()
meters=MetersCache()


__all__ = ['meta','pipes','meters']
