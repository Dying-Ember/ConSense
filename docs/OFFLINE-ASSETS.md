# 离线资产清单与恢复

30 个运行分片共 **21,774,514,180 字节（约 21.77 GB）**，通过交付介质提供。上传到 GitHub LFS 会占用仓库所有者的 LFS 存储额度，公开仓库用户下载这些文件也会计入所有者的下载流量，超过包含的额度会产生费用。仓库保留恢复脚本、清单和示例配置。[GitHub LFS 计费说明](https://docs.github.com/en/billing/concepts/product-billing/git-lfs)

交付介质根目录为 `E:\ConSense-Engineer-Delivery-20261102\`。交付介质只用于交接，换机或清理前须先备份到 NAS。

## NAS 备份

完整交付介质已备份至 NAS，逐文件 SHA-256 校验通过。具备共享访问权限的人员可向项目维护人获取备份位置和恢复说明。

恢复时，先将整套介质从 NAS 复制到新的本地目录，核对文件大小和 SHA-256。再将该本地目录作为介质来源，按下文步骤恢复运行环境、模型和 SL 数据。

## 运行环境分片

以下文件全在 `E:\ConSense-Engineer-Delivery-20261102\competition-assets\runtime-bundles\`。完整归档的大小、SHA-256 和分片顺序由 [runtime-manifest.json](../competition-assets/runtime-bundles/runtime-manifest.json) 记录。

| 文件名 | 字节数 | SHA-256 |
| --- | ---: | --- |
| `app-font.tar.gz.part-000` | 183420901 | `ee1464203e60aa86089b1f75045e4d4b3782fe8d7280fcacc0806964dbf36240` |
| `app-logging-config.tar.gz.part-000` | 974 | `63a5a511622b08d38e070e323a733b7248b92d1f122766e5c4d6fa3738b9af55` |
| `app-renderer-config.tar.gz.part-000` | 339 | `61b8ab9a19cfb04676e8aab284fe4d5f3ab582a318aeb8ec0e6c6e1d5fec98ac` |
| `common-etc.tar.gz.part-000` | 5957 | `d26b4ad3f85981ef51a5feac99cee21eae3c0b10440e2876e1ff812cb9ce6852` |
| `common-rootfs.tar.gz.part-000` | 148896372 | `1064891aaf98ec16d158c8eeb11373a4c91d60e8b5c1d7c68d0f70f96763ebe1` |
| `gpu-mineru.tar.gz.part-000` | 1800000000 | `a252e808810e50b995a3e12854df596101c988e41695fffc60c85221791bc420` |
| `gpu-mineru.tar.gz.part-001` | 1800000000 | `b72fb98a27c1d2c2c9ec6aa9c0a7f871ad352461d154ffb6733cfe9f5a55fbf5` |
| `gpu-mineru.tar.gz.part-002` | 1800000000 | `d52ba1d679f6e033dbf8009fd6adc5246f2832bc6949643d397884d771a306b3` |
| `gpu-mineru.tar.gz.part-003` | 322341173 | `14ecb70ee3c0e0cc5c0de73bc1bc966e907ba0c7ec8297e80ac4f842f32f0674` |
| `gpu-ocr-assets.tar.gz.part-000` | 2390976 | `402e684e5dd19de78ed9a10903a601e6368ccfd63bd6705dc482b2a1d0f64915` |
| `gpu-ocr-deps.tar.gz.part-000` | 118250 | `60c2fc05c29d4aef5d069e448243a4049efc2f74a8c47a9eb8bb1cb4785cf32d` |
| `gpu-paddle.tar.gz.part-000` | 1800000000 | `90c4fe73640870e301ccc09261da915d2f0291666a42ef8b6f159fb2cd7f972c` |
| `gpu-paddle.tar.gz.part-001` | 1800000000 | `55c1f541b86de74afc30594d29b07550c1d2d9ea3c6902c9595e7d936c168388` |
| `gpu-paddle.tar.gz.part-002` | 1800000000 | `6539563daba5838ac7da5db73f68d836c718f23db7a3939d58ba09619bc08b6a` |
| `gpu-paddle.tar.gz.part-003` | 1181650896 | `b2f81d82f800b053a8afbb524aed1a92de7420921d9650fcda6a132c35ca4d91` |
| `gpu-retrieval.tar.gz.part-000` | 1800000000 | `77bffdb00c26520c72724e1717e83a6e9b9064d2adeb077767aeecaf8e7f28cd` |
| `gpu-retrieval.tar.gz.part-001` | 1800000000 | `b96279bf5120a9d768cb1867ba1d679455362a6edfbd9805989689fbe2988253` |
| `gpu-retrieval.tar.gz.part-002` | 734245806 | `838e25c044428b3cbca9e7598dfcc8ff4b837bae9f08bd75e1ab6d47c4d9bdb6` |
| `gpu-tools.tar.gz.part-000` | 2435303 | `32bba7bce14ab1b09f9f86d1fd838690bb6dcf87a0d6f0b6edd46bac52f3bbc3` |
| `gpu-usr.tar.gz.part-000` | 251682526 | `eee59bfb057bfe82bc3a1731f072ea45867fb2270493b32ec0550014de06ba31` |
| `h2-classes.tar.gz.part-000` | 8828 | `32fecc611272b908d797a6000ef4631f8b28c1d2263f835462c83715579289c5` |
| `java-trust.tar.gz.part-000` | 97181 | `0a2760b73874cb0e1c874d4154f6a6d6e84d6f26e04add88d3704bab5f9cf129` |
| `jre.tar.gz.part-000` | 74913362 | `1c4129e2999df11c52ef68f92dccb4c2a43c8595092c628b13b689e5127e6f6b` |
| `source-env.tar.gz.part-000` | 1800000000 | `4526f59324eacfd618af3ff22fd882b03dc675d33428838a1d0b2f1f5065fa66` |
| `source-env.tar.gz.part-001` | 1800000000 | `3f671b65eb0d2aebcb7e4f6186dab294e59099a44460bcf832d0ced4965f7f6a` |
| `source-env.tar.gz.part-002` | 740672021 | `af5ff8f820c287a17d576d48398c2ac27906eeaa38f7bae57fa6057cfe0b8903` |
| `source-identity-ocr.tar.gz.part-000` | 119111150 | `a92a7d0d01b76ff91f7ba3dcab9cafb392c13a0c7c014424fdbfd7dbb4daf21b` |
| `source-ocr-extra.tar.gz.part-000` | 8311119 | `783fd49bf947cf115d8a7fed760d6bdfef781b8ff044d624bf4021d95e1c31f9` |
| `source-ocr-gl.tar.gz.part-000` | 1180300 | `bd55f805e38ce50163b7936547ed949b68a155e8e959e3a1d350434f1ac9a0f7` |
| `source-tools.tar.gz.part-000` | 3030746 | `ef118d41a4f29972f3db7846ad7b3fc21f08e48ad33f5a89d43be5e04abf38e7` |

## `main` 已有的 17 个历史 Git LFS 对象

仓库中的这 17 个路径保留 LFS 指针，实体须从 `E:\ConSense-Engineer-Delivery-20261102\competition-assets\` 取得。下表路径相对于该目录。介质上逐项核验了路径、字节数和 SHA-256，均与指针一致。

| 介质内相对路径 | 字节数 | SHA-256 |
| --- | ---: | --- |
| `models/embedding/46abdb4cec61a76eb5b18a1525ecceabba5744251e4fe3444bd36e30c1ca9719/snapshot/pytorch_model.bin.part-000` | 1800000000 | `dbb34538a4e4243961b5bd35e807b178c04f34ad73836070c0e01878a27f27a1` |
| `models/embedding/46abdb4cec61a76eb5b18a1525ecceabba5744251e4fe3444bd36e30c1ca9719/snapshot/pytorch_model.bin.part-001` | 471145830 | `0ac414a7c92a2b9b994938cbce66a007a070f0bef44812a3b3b296d60dca2938` |
| `models/mineru-base/model.safetensors.part-000` | 1800000000 | `502e125adf663d5c5811dae13b2f77ae08cd8887a710c886cc67dc1fde6bcca5` |
| `models/mineru-base/model.safetensors.part-001` | 512126640 | `26e8fe0961706537c71eb5a5b243da5076792e4775fa47273bde496d07695ca1` |
| `models/mineru-onnx/Layout/PP-DocLayoutV2/inference.onnx` | 213963712 | `cd540dc296ff3115fe78efa65b68501e6a8dc74b198acc9834a725ffaa095aac` |
| `models/mineru-onnx/MFR/pp_formulanet_plus_m/PP-FormulaNet_plus-M.onnx` | 591263297 | `20a32595c2b30282dcd069e6295e9fad96115697beb66acb9b681b814006d193` |
| `models/mineru-r153-adapter/adapter_model.safetensors` | 17645176 | `8aeb6d6086191eee85f062be1edb0559e1e5a305ec1ce9a78ba3e2dbe8d96168` |
| `models/paddle-layout/inference.pdiparams` | 130806572 | `70bd316b0582769ec968829fd1feb1a6a58b7c941b938327e551b6b12b45c137` |
| `models/paddle-r76/model.safetensors` | 1917255968 | `fcf5c8a01658e94f8ef5d2819b13e6d115808894db03effd548eeb80bfc27020` |
| `models/reranker/5472fbe9a055019957d811a8e28c2a76abd0043d0c8b8c06e997fe8cba8b5603/snapshot/model.safetensors.part-000` | 1800000000 | `e7680a7981bc303d34d6100dd3d537230dd323dcbc77cf26cc2b050239aed4d4` |
| `models/reranker/5472fbe9a055019957d811a8e28c2a76abd0043d0c8b8c06e997fe8cba8b5603/snapshot/model.safetensors.part-001` | 471071852 | `8d61aafddcd875e28240ef41cc5714b2b7d32139a39a98b3bcf4ff4a2db4d68c` |
| `sl/competition/collection.snapshot` | 188523520 | `f1d44e44d81902c2479d3659364ee3d2a916cfa797c2819763dd97fff6f38e61` |
| `sl/competition/corpus.jsonl` | 150417969 | `f5fc869e62ad92f7c7c3134ba131040ce0499c52ef6f94b221bf522c0ed78155` |
| `sl/competition/metadata.json` | 213652673 | `2321e667b90fd374c2839beab98d054e35c54354e549c092b2835755a071354a` |
| `sl/six/collection.snapshot` | 420101632 | `4c1f296deda3ef157f93af76f72b6ad6cf25574473d9fd24b40245aabf1e5587` |
| `sl/six/corpus.jsonl` | 297478097 | `49ebdb7449155aa7ca5fb186bb6f4b1125fbcf64c293c9365b751ad9d3e4afd8` |
| `sl/six/metadata.json` | 439548352 | `78dfd39d35cdd8b563bf434c6edc8b8f09a2bb5a7e54870f40b4a3698fa16405` |

## 在 Linux 或 WSL 中恢复

把介质作为读取来源，在仓库的独立可写副本中恢复。新克隆时可在 `git clone` 前设置 `GIT_LFS_SKIP_SMUDGE=1`，跳过自动下载历史 LFS 对象。下列命令从可写副本的仓库根目录运行。恢复目录需要同时容纳分片、合并归档、解压文件和模型。

复制运行分片后执行运行环境恢复脚本。脚本按清单顺序验证每个分片和合并归档的大小及 SHA-256。目标文件已存在时，脚本会核对内容并保留该文件，遇到不同内容会停止。

```bash
set -euo pipefail
MEDIA='/mnt/e/ConSense-Engineer-Delivery-20261102'  # WSL 示例，改成实际挂载路径
cp -- "$MEDIA/competition-assets/runtime-bundles/"*.tar.gz.part-* competition-assets/runtime-bundles/
python3 scripts/restore-competition-runtime.py
```

恢复模型和 SL 数据时，从同一介质将上表文件复制到仓库对应路径，替换这 17 个工作区指针文件。以下命令使用 Git LFS 读取指针清单，复制并校验实体。运行模型恢复脚本时，它会按 [split-models.json](../competition-assets/models/split-models.json) 合并和校验分片模型。

```bash
set -euo pipefail
MEDIA='/mnt/e/ConSense-Engineer-Delivery-20261102'  # 改成实际挂载路径
git lfs ls-files --long --include='competition-assets/models/**,competition-assets/sl/**' HEAD |
  while read -r oid marker path; do
    cp -- "$MEDIA/$path" "$path"
    printf '%s  %s\n' "$oid" "$path" | sha256sum -c -
  done
python3 scripts/restore-competition-models.py
```

合并后在 Linux 按组件解压并核对符号链接和文件权限。容器路径和挂载方式见 [运行环境分片说明](../competition-assets/runtime-bundles/README.md)，SL 快照恢复、来源重绑和后续启动检查见 [比赛五容器部署说明](COMPETITION-DEPLOYMENT.md)。
