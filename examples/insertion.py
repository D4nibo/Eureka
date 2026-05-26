# Marker uses multiprocessing under the hood. Since Windows uses spawn() instead
# of fork(), the subprocesses will reimport the main-module and re-execute it.
# To avoid this we should guard the module in order for it to be ran once.

if __name__ == "__main__":
    from controller import RagFacade
    from rag_enum import Chunkers, Extractors
    
    print('Inserting files using recursive based chunker')
    eureka = RagFacade(extractor=Extractors.TEXT, 
                       chunker=Chunkers.RECURSIVE_TEXT, 
                       collection='markdown')
    
    eureka.insert_files()
