# Notes

Single integer-stream parse, adjacency lists, multi-source binary-heap Dijkstra per map. Verified on the public sample (5 11) and 200 random maps against Bellman-Ford; 32 maps / 80k roads ran about 0.10s locally. Kit contract: main.py reads /input/<id>.in, writes /output/<id>.out, 0.75s per test, hidden tests total roughly 30k-80k roads.
