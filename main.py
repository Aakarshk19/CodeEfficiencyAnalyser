print('running')

from parser.extractor import extract_features
from examples.sample_code import code

if __name__ == "__main__":
    result = extract_features(code)
    print(result)