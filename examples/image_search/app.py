import argparse
import json
from pathlib import Path
import numpy as np
from PIL import Image, ImageOps
from sentence_transformers import SentenceTransformer


def index_images(folder, model):
    paths, vectors = [], []
    for path in sorted(Path(folder).rglob('*')):
        if path.suffix.lower() not in ('.jpg', '.jpeg', '.png', '.webp'):
            continue
        try:
            with Image.open(path) as image:
                rgb = ImageOps.exif_transpose(image).convert('RGB')
                vector = model.encode([rgb], normalize_embeddings=True)[0]
        except (OSError, ValueError):
            continue
        paths.append(str(path))
        vectors.append(vector)
    return paths, np.asarray(vectors)


def run(folder, query, tags, limit=10):
    model = SentenceTransformer('sentence-transformers/clip-ViT-B-32')
    paths, vectors = index_images(folder, model)
    if not paths:
        return []
    query_vector = model.encode([query], normalize_embeddings=True)[0]
    scores = vectors @ query_vector
    tag_vectors = model.encode(tags, normalize_embeddings=True) if tags else None
    results = []
    for i in np.argsort(-scores)[:limit]:
        suggested = []
        if tag_vectors is not None:
            similarities = tag_vectors @ vectors[i]
            suggested = [tags[j] for j in np.argsort(-similarities)[:3]]
        results.append({'image': paths[i], 'score': float(scores[i]), 'suggested_tags': suggested})
    return results


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('folder')
    parser.add_argument('query')
    parser.add_argument('--tags', nargs='+', default=['portrait', 'concert', 'landscape', 'food', 'architecture', 'crowd'])
    args = parser.parse_args()
    print(json.dumps(run(args.folder, args.query, args.tags), indent=2))
