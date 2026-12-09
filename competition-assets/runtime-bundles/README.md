# 比赛镜像外置运行环境

本目录保存 Linux 外置运行文件的分片清单和挂载说明。30 个分片实体随交付介质提供。镜像和应用、模型、数据分别交付，这些归档仅包含外置运行依赖。归档保留 Linux 文件模式和符号链接，请在 Linux 上解压。目标平台、驱动、数据库、模型质量及业务流程需要另外验证。

## 从交付介质恢复

先按 [离线资产清单与恢复](../../docs/OFFLINE-ASSETS.md) 将分片复制到可写的 Linux 工作目录，在该目录运行恢复脚本。脚本按 `runtime-manifest.json` 核验分片和合并归档的大小及 SHA-256，并保留已有归档。合并后的 `.tar.gz` 属于本地生成文件。确认目标目录为空且有足够空间，再逐个解压到独立子目录。

```sh
R="$(pwd -P)/competition-assets/runtime-bundles"
D="/path/to/consense-delivery/runtime-unpacked"  # 改为现场持久磁盘目录
for archive in "$R"/*.tar.gz; do
  name="$(basename "$archive" .tar.gz)"
  test ! -e "$D/$name" || { echo "目标已存在：$D/$name" >&2; exit 1; }
  mkdir -p "$D/$name"
  tar --no-same-owner -xzf "$archive" -C "$D/$name"
done
```

下面的来源路径相对于 `runtime-unpacked`；挂载目标是容器内路径，现场将其转换成宿主机绝对路径。所有这些运行依赖只读挂载。创建数据、临时、日志目录及其权限时使用赛方提供的持久存储，不将本目录作为可写业务状态。

部分源目录为属组可读但其他用户不可读，例如字体目录为 `550`、渲染配置为 `440`。`--no-same-owner` 不保证容器 UID/GID 10001 能访问解压结果；应由现场存储管理员为这些文件授予该身份读取和遍历权限，并单独为数据及日志目录授予写权限。Kubernetes 挂载本身不会绕过磁盘权限。

| 归档 | 解压后的来源 | 容器内目标 |
| --- | --- | --- |
| common-rootfs | `common-rootfs/usr` | App、H2、Qdrant、Source 的 `/usr` |
| common-rootfs | `common-rootfs/etc/ld.so.cache` | 各角色 `/etc/ld.so.cache` |
| common-rootfs | `common-rootfs/etc/ssl/certs/ca-certificates.crt` | Qdrant `/etc/ssl/certs/ca-certificates.crt` |
| common-etc | `common-etc/etc/` | 按程序实际需要提供 `/etc/python3.12`、`/etc/alternatives` 和 `/etc/ssl/openssl.cnf` |
| gpu-usr | `gpu-usr/usr` | GPU `/usr` |
| jre | `jre/usr/lib/jvm/java-17-openjdk-amd64` | App、H2 的 `/runtime/jre` |
| jre | `jre/etc/java-17-openjdk` | App、H2 的 `/etc/java-17-openjdk` |
| java-trust | `java-trust/cacerts` | App `/runtime/qwen-trust/cacerts`；Java 默认链接需要时另挂到 `/etc/ssl/certs/java/cacerts` |
| app-font | `app-font/ticket08-font-jpeg-color-runtime-20261101-a1` | App `/runtime/font-runtime` |
| app-renderer-config | `app-renderer-config/ticket14-renderer-config-20261102-a1` | App `/runtime/renderer-config` |
| app-logging-config | `app-logging-config/app-logging-20261031-a1` | App `/runtime/logging-config` |
| h2-classes | `h2-classes/h2-serial02-probe` | H2 `/runtime/classes` |
| source-tools | `source-tools/source-tools` | Source `/runtime/tools` |
| source-env | `source-env/source-20261030` | Source `/runtime/envs/source` |
| source-ocr-extra | `source-ocr-extra/source-ocr-extra-20261030` | Source `/runtime/envs/source-ocr-extra` |
| source-identity-ocr | `source-identity-ocr/source-identity-ocr-20261030-attempt1` | Source `/runtime/envs/source-identity-ocr` |
| source-ocr-gl | `source-ocr-gl/source-identity-ocr-gl-20261030-attempt1` | Source `/runtime/envs/source-identity-ocr-gl`；其 `lib` 子目录也供 GPU `/runtime/ocr-gl` |
| gpu-tools | `gpu-tools/gpu-tools` | GPU `/runtime/tools`，Source `/runtime/reuse-gpu-tools` |
| gpu-retrieval | `gpu-retrieval/retrieval` | GPU `/runtime/envs/retrieval` |
| gpu-mineru | `gpu-mineru/ocr-mineru-copy-attempt2-20261030` | GPU `/runtime/ocr-envs/mineru` |
| gpu-paddle | `gpu-paddle/ocr-paddle-adopted-attempt4-20261030` | GPU `/runtime/ocr-envs/paddle` |
| gpu-ocr-deps | `gpu-ocr-deps/deps` | GPU `/runtime/ocr-deps` |
| gpu-ocr-assets | `gpu-ocr-assets/runtime-assets` | GPU `/runtime/ocr-models/runtime-assets` |

App 发布物、H2 JAR、Qdrant 程序分别见 `competition-assets/runtime/app-release`、`runtime/h2`、`runtime/qdrant`；模型见 `competition-assets/models`。GPU 的 `/usr/bin/python3.12` 在预演中另行挂载，与本包 `gpu-usr/usr/bin/python3.12` 字节一致。JRE 和 Python 内的绝对符号链接依赖以上容器内路径；Java trust store 是否按现场配置生效、实际 GPU 驱动是否兼容均须核验。部署配置、Qwen/vLLM、数据库和可写持久目录不由本包自动生成。

OCR 原预演使用的 PingFang 字体标明不得分发，本包改带 Apache-2.0 的 Droid Sans Fallback 字体和许可通知。`competition-assets/config/ocr/paddle-native.json` 是对应的新候选，SHA-256 为 `0023b495c85aade0cf2bf35a5abc0024e30456764fc2110c3d8e4a3e40b8a5bf`；原始文件只作为 `paddle-native-pingfang-historical.json` 保留。部署时须使用新文件并重新生成依赖它的 `nativeConfigSha256` 和 OCR/GPU 配置 pin，不能沿用旧哈希。该字体已通过本机 Pillow 单字渲染检查，尚未验证完整 OCR 或排版效果。App 字体包不包含授权范围受限的 Microsoft 字体，可能发生字体回退，文档版式需现场复核。
