# Dependency source delivery for 0.2.0

The unchanged [English and HTTP dependency bundle](https://github.com/merlinz165/echolaut-phoneme-api/releases/download/v0.1.0/dependencies.tar) contains unmodified upstream source archives with their own license files and notices. No Python wheels, operating system, container, prebuilt native libraries or Python interpreter are distributed. These aggregate components retain their own licenses. Digests cover nested archives.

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


## German worker

These are independently installed, unmodified runtime packages. Each source link identifies the upstream distribution. Hashes and platform-specific wheels are pinned in runtimes/german/uv.lock. The PyTorch source tag includes submodule references. OpenPronounce source is also included in this release. See GERMAN.md for attribution, native packages and instructions.

| Package | Linux CPU version | License |
| --- | --- | --- |
| [certifi](https://files.pythonhosted.org/packages/51/33/4cd27639502f010084bcef7a2036391dd637439901341ce1a530f36f6e51/certifi-2026.11.20.tar.gz) | 2026.11.20 | MPL-2.0 |
| [cffi](https://files.pythonhosted.org/packages/9e/ef/008a1939e372c06329a3fce4279c02f328488f3526744906eeec3da7ad5f/cffi-2.1.1.tar.gz) | 2.1.1 | MIT-0 |
| [charset-normalizer](https://files.pythonhosted.org/packages/c2/c3/cae6d3bdefd96a941ffc247c714ac4babc488a69012e11c058f6c17c6c47/charset_normalizer-3.5.3.tar.gz) | 3.5.3 | MIT |
| [click](https://files.pythonhosted.org/packages/b9/2e/0090cbf739cee7d23781ad4b89a9894a41538e4fcf4c31dcdd705b78eb8b/click-8.1.8.tar.gz) | 8.1.8 | BSD-3-Clause |
| [cloudpickle](https://files.pythonhosted.org/packages/59/df/0bf7ef6c2534c140bb4c3d787e1557542e50a96b393659efaa4f39f9a45a/cloudpickle-3.1.3.tar.gz) | 3.1.3 | BSD-3-Clause |
| [decorator](https://files.pythonhosted.org/packages/4e/a2/dc08c667e7e51cb035ffab38ae98d7d0f249092591130db4f67dc26b0021/decorator-5.3.2.tar.gz) | 5.3.2 | BSD-2-Clause |
| [fastdtw](https://files.pythonhosted.org/packages/99/43/30f2d8db076f216b15c10db663b46e22d1750b1ebacd7af6e62b83d6ab98/fastdtw-0.3.4.tar.gz) | 0.3.4 | MIT |
| [filelock](https://files.pythonhosted.org/packages/40/b8/a74f3f881abc18a1c5a79db682eeaef2913703dc9c1b7abb39b880285f5b/filelock-4.3.3.tar.gz) | 4.3.3 | MIT |
| [fsspec](https://files.pythonhosted.org/packages/77/cd/9be253869fc42e764de7f3dedd6969af7d44ff9c3375214a3442a6f3fc08/fsspec-2026.9.0.tar.gz) | 2026.9.0 | BSD-3-Clause |
| [gTTS](https://files.pythonhosted.org/packages/57/79/5ddb1dfcd663581d0d3fca34ccb1d8d841b47c22a24dc8dce416e3d87dfa/gtts-2.5.4.tar.gz) | 2.5.4 | MIT |
| [hf-xet](https://files.pythonhosted.org/packages/2f/18/d91c20f815df6cc496a5d0ad8db6d274dad5c0cfcd59babfa2440a9aba44/hf_xet-1.8.0.tar.gz) | 1.8.0 | Apache-2.0 |
| [huggingface_hub](https://files.pythonhosted.org/packages/7c/b7/8cb61d2eece5fb05a83271da168186721c450eb74e3c31f7ef3169fa475b/huggingface_hub-0.36.2.tar.gz) | 0.36.2 | Apache |
| [idna](https://files.pythonhosted.org/packages/7b/f2/49de8a3ad60ecb57466235a74f9446cf644604ae187b9d8bde736ba95a62/idna-3.21.tar.gz) | 3.21 | BSD-3-Clause |
| [Jinja2](https://files.pythonhosted.org/packages/df/bf/f7da0350254c0ed7c72f3e33cef02e048281fec7ecec5f032d4aac52226b/jinja2-3.1.6.tar.gz) | 3.1.6 | BSD-3-Clause |
| [joblib](https://files.pythonhosted.org/packages/d5/1d/537ab090f302b838943a1b56497dd53059b9a9b46a074936470173a2e207/joblib-1.6.0.tar.gz) | 1.6.0 | BSD-3-Clause |
| [lazy-loader](https://files.pythonhosted.org/packages/19/8c/0f2ff2a8b7513e68871a74740c17a504b0488c679b379e6445ebb7bd78dc/lazy_loader-0.6.tar.gz) | 0.6 | BSD-3-Clause |
| [librosa](https://files.pythonhosted.org/packages/ad/f4/133b113a57c2fc2051feb38610ad5c7145f8d9091ab467683c3f18adf4fe/librosa-1.0.1.tar.gz) | 1.0.1 | ISC |
| [llvmlite](https://files.pythonhosted.org/packages/11/c5/907cec40688a34eb489cded74d555e1ee4af8cf49d83e03dba2c2d4cfe27/llvmlite-0.50.0.tar.gz) | 0.50.0 | BSD-2-Clause AND Apache-2.0 WITH LLVM-exception |
| [MarkupSafe](https://files.pythonhosted.org/packages/38/9b/e422a865e1d5d57d0e509b4e0bf1c1a70a7f6382c29a5aa428df994c8bc8/markupsafe-3.0.4.tar.gz) | 3.0.4 | BSD-3-Clause |
| [mpmath](https://files.pythonhosted.org/packages/e0/47/dd32fa426cc72114383ac549964eecb20ecfd886d1e5ccf5340b55b02f57/mpmath-1.3.0.tar.gz) | 1.3.0 | BSD |
| [msgpack](https://files.pythonhosted.org/packages/cc/52/1ec7ead2c7528bf3d1db73e886fa4df10f9e6f0eb7854a448b7090cfcef7/msgpack-1.2.4.tar.gz) | 1.2.4 | Apache-2.0 |
| [narwhals](https://files.pythonhosted.org/packages/21/bd/32c2662552830d075410d310abde00955c1ade094f51e01ad250e15bc42f/narwhals-2.30.0.tar.gz) | 2.30.0 | MIT |
| [networkx](https://files.pythonhosted.org/packages/dc/76/3af777226b63a5e64a6b36b1ec5855c14e2b94a37096d4760e595fc43511/networkx-3.7.tar.gz) | 3.7 | BSD-3-Clause |
| [numba](https://files.pythonhosted.org/packages/0f/a4/a60b14d955b898ce00d815dfe14435ae3b30c1dd2587aa0a172e92310cf8/numba-0.68.1.tar.gz) | 0.68.1 | BSD |
| [numpy](https://files.pythonhosted.org/packages/4e/3a/8770c288c47f0b5c2a786d3c20e79f66fd245f2d42cd232d7cd5e00e83e5/numpy-2.5.5.tar.gz) | 2.5.5 | BSD-3-Clause and bundled notices |
| [openpronounce](https://files.pythonhosted.org/packages/51/50/0b799b20de1e217b957df120fb904c1d7d230c27801a1c376bf687dcb405/openpronounce-1.1.0.tar.gz) | 1.1.0 | AGPL-3.0-or-later |
| [packaging](https://files.pythonhosted.org/packages/c3/75/ffb1dc0ed12352139fb4ca0e3fde4325a23e3d0f3f40efe89717bc4f557b/packaging-26.4.tar.gz) | 26.4 | Apache-2.0 OR BSD-2-Clause |
| [platformdirs](https://files.pythonhosted.org/packages/d6/96/549558270586699a271a18b1111482dc3fc39baa0ef61d183e230d2c961d/platformdirs-4.14.9.tar.gz) | 4.14.9 | MIT |
| [pooch](https://files.pythonhosted.org/packages/83/43/85ef45e8b36c6a48546af7b266592dc32d7f67837a6514d111bced6d7d75/pooch-1.9.0.tar.gz) | 1.9.0 | BSD-3-Clause |
| [pycparser](https://files.pythonhosted.org/packages/cb/27/eeb9f307bf07060f3d9f9aa0fb8c15b01bdfded0a941e4b2719c7f94cacd/pycparser-3.12.tar.gz) | 3.12 | BSD-3-Clause |
| [PyYAML](https://files.pythonhosted.org/packages/76/b8/c0b780928e2fb1c87e9e375818c6f121da2398b071012d1747be300b83f4/pyyaml-6.0.4.tar.gz) | 6.0.4 | MIT |
| [RapidFuzz](https://files.pythonhosted.org/packages/9a/60/4556b7bbb1481b7dd6e74c5d6cade032a50eb9f85e755f006d7d9ab474f0/rapidfuzz-3.14.7.tar.gz) | 3.14.7 | MIT |
| [regex](https://files.pythonhosted.org/packages/c6/ce/00ee9dca7b505c0a7a75f887f45d85869d1f38c136ee6ef40c1da2939235/regex-2026.12.6.tar.gz) | 2026.12.6 | Apache-2.0 AND CNRI-Python |
| [requests](https://files.pythonhosted.org/packages/ac/c3/e2a2b89f2d3e2179abd6d00ebd70bff6273f37fb3e0cc209f48b39d00cbf/requests-2.34.2.tar.gz) | 2.34.2 | Apache-2.0 |
| [safetensors](https://files.pythonhosted.org/packages/45/06/f955dbbb1859e3bd23c8ac6141af5106e7ad5fedec4a3a6e3d60f94b7001/safetensors-0.8.0.tar.gz) | 0.8.0 | Apache-2.0 |
| [scikit-learn](https://files.pythonhosted.org/packages/d2/eb/eaf5e07fcc0da7149b0e084f24e54edd7441b9a89ce7e034032ae97fe3a0/scikit_learn-1.9.1.tar.gz) | 1.9.1 | BSD-3-Clause |
| [scipy](https://files.pythonhosted.org/packages/7e/74/66de6258867beb2ef08f35f9f2ac017a52cacd5081714d239ff1a442d458/scipy-1.18.1.tar.gz) | 1.18.1 | BSD-3-Clause and bundled notices |
| [setuptools](https://files.pythonhosted.org/packages/70/b3/c19426f783614d625699a4b247faf628ea9ab1db228674491767b417f9e1/setuptools-84.2.1.tar.gz) | 84.2.1 | MIT |
| [soundfile](https://files.pythonhosted.org/packages/d2/db/949331952a6fb1c5b12e9de80fd08747966c2039d1a61db4764fbd3981c2/soundfile-0.14.0.tar.gz) | 0.14.0 | BSD 3-Clause License |
| [soxr](https://files.pythonhosted.org/packages/e4/a7/cd99c520343c2e080704912d1cf3c94afcbc4ff1e7c6f3360b9a0d272641/soxr-1.2.0.tar.gz) | 1.2.0 | LGPL-2.1-or-later |
| [sympy](https://files.pythonhosted.org/packages/83/d3/803453b36afefb7c2bb238361cd4ae6125a569b4db67cd9e79846ba2d68c/sympy-1.14.0.tar.gz) | 1.14.0 | BSD |
| [threadpoolctl](https://files.pythonhosted.org/packages/56/97/b4748951a683e369513691c8eea33d100298d556308dcb0ab66b132a67f0/threadpoolctl-3.8.0.tar.gz) | 3.8.0 | BSD-3-Clause |
| [tokenizers](https://files.pythonhosted.org/packages/73/6f/f80cfef4a312e1fb34baf7d85c72d4411afde10978d4657f8cdd811d3ccc/tokenizers-0.22.2.tar.gz) | 0.22.2 | Apache-2.0 |
| [torch](https://github.com/pytorch/pytorch/tree/v2.15.0) | 2.15.0+cpu | BSD-3-Clause and bundled notices |
| [tqdm](https://files.pythonhosted.org/packages/0d/ea/b2a5bd54b28a324dae8211928b2d730b6547500342c7e6c6dea08bd0a485/tqdm-4.70.1.tar.gz) | 4.70.1 | MPL-2.0 AND MIT |
| [transformers](https://files.pythonhosted.org/packages/c4/35/67252acc1b929dc88b6602e8c4a982e64f31e733b804c14bc24b47da35e6/transformers-4.57.6.tar.gz) | 4.57.6 | Apache 2.0 License |
| [typing_extensions](https://files.pythonhosted.org/packages/f6/cc/6253133b5bb138fc3306cebfbda2c520f545d36b5be2c7255cc528bb45d6/typing_extensions-4.16.0.tar.gz) | 4.16.0 | PSF-2.0 |
| [urllib3](https://files.pythonhosted.org/packages/e3/05/b17359e1cefb4f909b5e40b1b90a496d987258916dbbf88e842c729f510e/urllib3-2.8.0.tar.gz) | 2.8.0 | MIT |
