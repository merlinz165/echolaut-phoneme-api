# Dependency source delivery for 0.1.0

Release asset `dependencies.tar` contains unmodified upstream source archives with their own license files and notices. No Python wheels, operating system, container, prebuilt native libraries or Python interpreter are distributed. These aggregate components retain their own licenses. Digests cover nested archives.

ONNX Runtime and FlatBuffers have no source distributions in this lock. The ONNX Runtime build reports commit fab30a4. We pin the full upstream commit and the matching FlatBuffers release. SoundFile reports libsndfile 1.2.2. Native builds may obtain further dependencies as described in upstream build files. This inventory covers the locked Python runtime set and libsndfile.

| Package | Version | Upstream license | Source SHA-256 |
| --- | --- | --- | --- |
| [annotated-doc](https://files.pythonhosted.org/packages/0b/7d/bdbf3062e5dae31da8b3de1e3269110beb93d268df4a7f6d22b167c6cee0/annotated_doc-0.0.7.tar.gz) | 0.0.7 | MIT | `0a30ef8f5322a4173720ae6712dc9a5e58f5a19868f3f167b4b5778db066c2b5` |
| [annotated-types](https://files.pythonhosted.org/packages/5f/56/a8120250d128bed162cd73c76d45f6ef9991f3e068f62a8ee060afa3104a/annotated_types-0.8.0.tar.gz) | 0.8.0 | MIT | `13b2beaad985e05e2d6407ee4c4f35590b11f8d693a258a561055cac8f64cab7` |
| [anyio](https://files.pythonhosted.org/packages/a1/98/7e457a3b014976887a050561955c0b76e1e7e2d6e27b78ecef2ef80518f2/anyio-4.16.0.tar.gz) | 4.16.0 | MIT | `59bb03251907983d1603d27c3087ddb1e93299ea2163adcdba37899a4fb12ffb` |
| [cffi](https://files.pythonhosted.org/packages/9e/ef/008a1939e372c06329a3fce4279c02f328488f3526744906eeec3da7ad5f/cffi-2.1.1.tar.gz) | 2.1.1 | MIT-0 | `dd31f52ea1086513bb9df30f8fcee9b8918323ae067a3d5b78bc826a000712be` |
| [click](https://files.pythonhosted.org/packages/45/37/edbf1b0707709013c0cf2e8317e03d97ed29bf4cac709fe328904ae92a38/click-8.5.1.tar.gz) | 8.5.1 | BSD-3-Clause | `9bbfada76703fd1d784b83eea012e3e8c6a001a876543ef104fa56aaaeb072b4` |
| [fastapi](https://files.pythonhosted.org/packages/8a/02/91e3416a8fdd715abb903a952a6bec7cdd8d14eed55d415fc8595524c319/fastapi-0.141.1.tar.gz) | 0.141.1 | MIT | `e8822fc40db1e1858054d7a949a888695bc9bdce70139178e33bd2871a453ca1` |
| [flatbuffers](https://github.com/google/flatbuffers/archive/refs/tags/v25.12.19.tar.gz) | 25.12.19 | Apache 2.0 | `f81c3162b1046fe8b84b9a0dbdd383e24fdbcf88583b9cb6028f90d04d90696a` |
| [h11](https://files.pythonhosted.org/packages/01/ee/02a2c011bdab74c6fb3c75474d40b3052059d95df7e73351460c8588d963/h11-0.16.0.tar.gz) | 0.16.0 | MIT | `4e35b956cf45792e4caa5885e69fba00bdbc6ffafbfa020300e549b208ee5ff1` |
| [idna](https://files.pythonhosted.org/packages/f4/93/83426e4c44739bb1a111a50d9bbb4a6153da9626b0a662a5abf646d95a02/idna-3.22.tar.gz) | 3.22 | BSD-3-Clause | `136575f565152762663bf6bd8c7f11b78fc2e31c9b7bc2305c5a7bc61b7788ed` |
| [libsndfile](https://github.com/libsndfile/libsndfile/archive/refs/tags/1.2.2.tar.gz) | 1.2.2 | LGPL-2.1-or-later | `ffe12ef8add3eaca876f04087734e6e8e029350082f3251f565fa9da55b52121` |
| [numpy](https://files.pythonhosted.org/packages/4e/3a/8770c288c47f0b5c2a786d3c20e79f66fd245f2d42cd232d7cd5e00e83e5/numpy-2.5.5.tar.gz) | 2.5.5 | BSD-3-Clause AND 0BSD AND MIT AND Zlib AND CC0-1.0 | `5cddc243c75114ba845f01b1f87aca1572dbf7b6c2d88636ed3e1d2bccd7f1bf` |
| [onnxruntime](https://github.com/microsoft/onnxruntime/archive/fab30a46491a40f5e4c968b80e8a59acbbb91b53.tar.gz) | 1.32.0 | MIT License | `b5e568e990dd07f9f8a48277baeded007db338156d0f2c6fc1e75de4340b0a68` |
| [packaging](https://files.pythonhosted.org/packages/7d/fa/3944b40b07da9ce895c0e6303a5ab7d53da063554f534556b134a54d6093/packaging-26.3.tar.gz) | 26.3 | Apache-2.0 OR BSD-2-Clause | `94edc256424af38762eb31306eed28beb9f0efc50a8837492c9d6fd6004aed79` |
| [protobuf](https://files.pythonhosted.org/packages/d9/89/5b8517baa72f84a67b8a307ba953c91057af618bf40bf676f3c03551f8f0/protobuf-7.36.2.tar.gz) | 7.36.2 | 3-Clause BSD License | `497d0463ff3316681da6c0b9e8d06cb465d61abce00b613ab42226175644d1bb` |
| [pycparser](https://files.pythonhosted.org/packages/cb/27/eeb9f307bf07060f3d9f9aa0fb8c15b01bdfded0a941e4b2719c7f94cacd/pycparser-3.12.tar.gz) | 3.12 | BSD-3-Clause | `f03387877eab82ce01bbdfd0ba7252ee55a90b1c708d5129e2ce915475cf1db6` |
| [pydantic](https://files.pythonhosted.org/packages/8e/25/3ec212432a6031b65f043eaca9c820ddf87c0d0aa330023e64f79fcb5db6/pydantic-2.14.4.tar.gz) | 2.14.4 | MIT | `7c19f1d46f8accf55a4617a6116e1ade64840870f397b846a2c53fb9019414ba` |
| [pydantic-core](https://files.pythonhosted.org/packages/fb/63/0ceb815a7762576027ce388544c573d440574f95afb1302a2496b96db548/pydantic_core-2.50.5.tar.gz) | 2.50.5 | MIT | `1e740886083ff95530d694e6a3f09ed914bcf92a496d16acd307c6c3484fc36d` |
| [soundfile](https://files.pythonhosted.org/packages/d2/db/949331952a6fb1c5b12e9de80fd08747966c2039d1a61db4764fbd3981c2/soundfile-0.14.0.tar.gz) | 0.14.0 | BSD 3-Clause License | `ba1c1a2d618bca5c406647c83b89f07cc8810fa506a50622a6993ba130c1de11` |
| [starlette](https://files.pythonhosted.org/packages/48/bb/3d8757f21e9a53d9035c9eb039a777047139a16bfdbedfc7a58241c3d914/starlette-1.10.0.tar.gz) | 1.10.0 | BSD-3-Clause | `b8399098d4c1e3522734f7235dc79b1fc967f96cf139c81e0fa30479e0685f9b` |
| [typing-extensions](https://files.pythonhosted.org/packages/f6/cc/6253133b5bb138fc3306cebfbda2c520f545d36b5be2c7255cc528bb45d6/typing_extensions-4.16.0.tar.gz) | 4.16.0 | PSF-2.0 | `dc983d19a509c94dba722ee6abd33940f7c05a89e243c47e907eb4db6f1a43e5` |
| [typing-inspection](https://files.pythonhosted.org/packages/ff/50/0195198eb1d75bab716bb0a813abea4cc394bfa17a92a189f021a34859af/typing_inspection-0.4.5.tar.gz) | 0.4.5 | MIT | `7f16c411e7930dc79596d42ab44672a3fe5f60eb34b781a1647e7872363120c7` |
| [uvicorn](https://files.pythonhosted.org/packages/f2/0f/3f86e61397dd33bf2ccf28188c40db6a740658aeebbbf6e7dbc101a1f487/uvicorn-0.52.4.tar.gz) | 0.52.4 | BSD-3-Clause | `73acfee47a0b133c5de13d219492d62d8a31e935f4fe6e41a232451a15379f86` |

## Conversion tools

The export uses unmodified, separately obtained general-purpose tools. No exporter wheels are included. The Dockerfile and scripts/export_koel.py specify the transformation. Tool sources are [PyTorch 2.8.0](https://github.com/pytorch/pytorch/tree/v2.8.0), [Transformers 4.57.3](https://github.com/huggingface/transformers/tree/v4.57.3), [ONNX 1.19.1](https://github.com/onnx/onnx/tree/v1.19.1) and [ONNX Runtime 1.23.2](https://github.com/microsoft/onnxruntime/tree/v1.23.2). The Hugging Face download helper is optional when using original.tar.
