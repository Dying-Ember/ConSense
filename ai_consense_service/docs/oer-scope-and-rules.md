<!-- competition-offline-assets-20261102 -->
**外置依赖与图谱恢复（2026-11-02 确认，2026-12-09 更新资产存放方式）：**先整理并交付五个轻量镜像所需离线依赖。运行分片实体随交付介质提供，仓库保留清单与恢复脚本。介质路径和校验见 [离线资产清单与恢复](../../docs/OFFLINE-ASSETS.md)，容器挂载见 [运行环境分片说明](../../competition-assets/runtime-bundles/README.md)。需保留全部已确认 SL 版本的向量资料，以及 Drafting 模板的已解析图谱；Drafting 图谱可以通过脚本恢复。现场配置、受限字体替换后的 OCR 实测、源身份及数据库一致性分别记录，不把分片交付视为业务验收。

<!-- competition-image-resource-32g-20261102 -->
**比赛镜像资源更新（2026-11-02，用户最新明确）：**用户要求重新核对资源并打包镜像，App 和 H2 的 Java 最大堆均为 32 GiB，写入镜像默认值；本次镜像调整是对下方 12:00 截止规则的明确例外，其他保护范围不变。GPU、CPU 和容器内存的实际分配由赛方平台控制，不把单卡 80 GB 当作每个进程的独立配额，也不凭历史采样臆造硬显存上限。新镜像的身份、扫描与赛方环境验证分别记录。

<!-- competition-delivery-file-size-20261102 -->

<!-- competition-resource-noon-priority-20261102 -->
**资源与门控最新要求（2026-11-02）：**优先在北京时间 12:00 前处理容器内问题；参照赛方 1×H800 80GB、27 vCPU、250GB RAM 的整机资源及冻结基线，结合本机实际能力给足资源，避免无依据的小堆、小 CPU 配额或重复门控导致重试。用户已允许 Java 堆 16 GiB、必要时 32 GiB；本机与赛方实际配额不同，容器上限不是物理资源预留，避免名义超配诱发物理内存耗尽。保留资料身份／版本、非 root、五容器、GPU 互斥和必要错误处理，不以省资源或额外证据门阻断 demo。


<!-- competition-noon-container-freeze-20261102 -->
**容器修改截止（2026-11-02 用户明确）：**北京时间 2026-11-02 12:00 后容器不能再修改，后续只处理容器外文件。截止前优先完成已证实必需的容器／镜像调整及外置接线，避免反复重启；外置修改是否无需重启须核实。保留在途业务和失败，发现无法在期限后通过外置文件解决的问题据实报告，不自行突破期限。

**比赛上传形式（2026-11-02，用户明确）：**五个容器镜像分别打成五个 tar 包；其他运行资产作为文件交付，每个文件不超过 50 GB。无需将所有资产合成单个大压缩包。已有归档、快照及同身份资产优先就地复用；核对每个交付文件大小、资产身份及目标环境挂载/路径。

<!-- competition-delivery-stability-priority-20261102 -->
**交付稳定优先（2026-11-02，用户明确）：**尽快稳定五个镜像及外置运行内容以便打包上传；不为性能优化、额外诊断或非必要门控增加依赖、修改镜像或反复切换。继续已有真实前端任务和必要交付核对；仅在证实 demo 运行或交付必需时才做最小修复，并记录实际影响。镜像、外置代码/配置/模型和运行数据分别核对，五镜像归档不代表外置资产齐全或业务已验收。

<!-- competition-vetting-parsing-boundary-20261102 -->
**Vetting 与解析责任边界（2026-11-02，用户明确）：**部分解析是资料解析环节的问题；Vetting 负责基于已解析结果查找和报告问题。应如实标明未解析范围及其对覆盖的影响，分别报告解析局限和 Vetting 的审查结果，不因解析不完整自动认定 Vetting 自身失败，也不把未解析内容称为已审查。继续使用 2b 资料与 2d Checklist，保留来源身份、版本核验及先贯通流程、取得完整可用结果后再评估正确率的要求。

<!-- competition-timeout-investigation-20261102 -->
**超时处理最新决定（2026-11-02，用户明确）：**出现超时先查实际处理流程、重复工作和不合理的冗余门控，能安全消除的先消除；确认流程与等待合理后才考虑增加业务超时。保持来源与版本核验，保留实际失败和已完成结果。

<!-- competition-vetting-2d-checklist-comments-20261102 -->
**Vetting 2d 验收最新决定（2026-11-02，用户明确）：**以赛方 2d Checklist 作为本轮 Vetting 输入，系统生成的结果与另一份既有 Vetting Comments 对照要点和格式；既有 Comments 是对照材料，不冒充系统本轮输出。先确保流程畅通和答案齐全，再评估对错；本轮对照 2d／2e 时检查要点及格式完整性，不以正确率作为本轮关卡。保留来源和结果状态，真实业务结果、覆盖和未决事项据实记录。

<!-- competition-project-index-isolation-20261102 -->
**项目向量资料隔离最新决定（2026-11-02，用户明确）：**Vetting／Advisory 的项目资料解析及向量索引按项目隔离；恢复或复用来源投影和索引时，必须核对同一项目、原件／资料版本与投影身份，不能借用其他项目或不同版本的投影与向量。SL 是各项目选择使用的共享标准资料，各版本独立区分；具体使用按项目所选单一版本绑定。缺失资料先查已保存的同身份资产与依赖，保留现有结果和未决状态，必要时再沿既有流程处理，不以绕过身份校验替代修复。

<!-- competition-four-template-authority-scc-choice-20261102 -->
**Drafting 原件与选版最新决定（2026-11-02）：**以 NTT、SCT、Word SCC 和另一版 PDF SCC 四份原件综合核对变量、原子拆解、关系图谱及影响范围；两版 SCC 互斥，每个项目识别和起草只能选一版。PDF 对应版若以 Word 替换，须核内容、版次并在当前文件重绑范围。未选原件与历史事实保留，待核内容不得冒称正确或已执行；具体要求及验收边界见[权威实施说明](specs/competition-container-external-runtime-20261029.md)。

<!-- competition-r153-retrain-20261101 -->

<!-- competition-frontend-full-acceptance-official-qwen-20261101 -->
**最新验收与 LLM 决定（2026-11-01，用户明确）：**赛方现场环境不作为本轮验收依据；本机验证容器与外部文件通信顺畅并符合已确认的比赛运行要求。修复实际阻断后，以纯前端交互使用一套模拟题完整跑通 Drafting，再使用赛方 2b、2d 文件夹完成 Vetting 与 Advisory，取得完整结果；本轮暂不评判正确率，但必须如实区分完整与部分、失败和来源。2d 含既有审查意见与清单，须区分输入原文和系统本轮生成结果。图纸仍按已确认规则识别并排除。LLM 本机通过外置配置指向千问官方 API、模型 `qwen3.8-27b`；比赛部署通过配置切回自部署 Qwen/vLLM，保持相同模型，不改业务调用链。官方 API 的凭据与调用结果不得泄露；可用性、实际模型身份与完整结果须实测。本条优先于较早“本机 Qwen 仅替身”和“赛方现场作为验收”的表述，保留此前失败与证据。

**最新授权（2026-11-01）：**R153 原权重已被历史清理删除，用户明确要求按原 R153 重新调整一次，新产物用于比赛资产及票 14 验证；不得冒称与旧权重字节相同。详见[权威实施说明](specs/competition-container-external-runtime-20261029.md)。

<!-- competition-sl-single-and-models-20261101 -->
**最新决定（2026-11-01）：**每个项目仅选一个 SL 版本，全部已确认版本供不同项目选择；逐一核查 OER 模型，若有调整过的权重，按最后一次实际调整作为比赛资产携带，并在票 14 使用对应资产验证。旧多选行为不再作为目标，训练产物身份、加载结果和模型质量据实报告。详见[权威实施说明](specs/competition-container-external-runtime-20261029.md)。

<!-- competition-business-assets-20261101 -->
**比赛预置业务资料最新决定（2026-11-01）：**重点交付 NTT、SCT、两版 SCC 的变量结构、原子拆解和影响范围，并支持其他模板替换；默认使用随包版本。PDF SCC 的比赛对应版本可能提供 Word，需按实际内容与版本重新绑定，不要求直接编辑 PDF。Vetting／Advisory 共用全部 SL 版本的独立向量库；其他项目资料比赛时可变，既有数据继续保留。具体边界及当前未完成项以[权威实施说明](specs/competition-container-external-runtime-20261029.md)为准。

<!-- competition-resource-baseline-20261101 -->
**资源配置最新要求（2026-11-01，用户明确）：**容器和运行时的内存、CPU、进程／线程等资源上限，应先核对冻结基准的既有运行方式、比赛配置和实际可用资源；不得自行设置缺乏依据的额外限制或为试探限制反复重启。发现实际资源不足时，依据已确认配置和现场情况做必要调整，保留比赛 demo 简化原则及已确认的五容器、非 root 和 GPU 互斥要求。

<!-- competition-demo-priority-20261101 -->
**比赛 demo 最新目标（2026-11-01，用户明确）：**以冻结基准的主要功能在比赛容器环境中能运行、演示结果大体正确为交付重点；保留必要的原有数据、配置、日志、资料身份及版本检查。继续满足已确认的五容器上限、非 root 运行及显卡任务互斥、所属进程清理等比赛运行约束；沿用现有接口和数据流，真实不兼容再做最小修复。**不再将生产级长期持久化架构改造、额外观察脚本、重复取证、全依赖闭包证明或逐进程显存量化设为 demo 前置。**以代表性真实演示路径验证实际功能，真实失败和未验证项照实记录；已有历史资料、原件、模型、数据及证据不得因范围调整而删除。本条优先于下方较早的更重工程验收与门控描述；实现和验收分别报告，不将替身或软件测试冒充真实赛方业务。

<!-- baseline-data-flow-priority-20261101 -->
**冻结基准数据流优先（2026-11-01，用户再次明确）：**以冻结提交的实际功能、调用链和接口为出发点实施容器化；优先通过外置配置指向对应服务，避免为了预演或取证重写既有业务接口、增加不必要的中间层与重复处理。Qwen 沿用原客户端接既定 vLLM，预演替身链不作为赛方必须架构；具体部署仍须满足已确认的五容器、非 root、GPU 共用准入和可证明释放。保留来源身份、版本与错误状态，不把未知释放认作通过。

<!-- evidence-validation-reuse-20261101 -->
**资料校验与重复处理（2026-11-01，用户确认）：**后续类似问题均保留资料身份、来源版本和结果正确性检查；优先消除可以安全复用的重复读取、计算与重建。只有在输入或版本变化、已有结果不能证明适用时才重新做必要处理；不得为提速跳过校验或将未验证的缓存当作有效结果。

<!-- competition-java-heap-20261101 -->
**比赛预演 Java 堆（2026-11-01）：**用户要求 Java 堆统一按 16 GiB 配置，必要时可提高到 32 GiB；容器总内存另留堆外余量，并按现场资源协调。配置调整及赛方配额、真实业务仍须分别验证，详见[实施说明](specs/competition-container-external-runtime-20261029.md)。

<!-- competition-managed-subagents-20261030 -->
**最新执行方式（2026-10-30）：**用户要求主控按现有 tickets 持续派出可协调的 subagent 实施直至完成，并持续更新 HTML 看板。子任务按真实依赖和文件归属并行；五容器、GPU、重任务位、共享看板及 Git 由主控协调，原 02／03／04 会话继续停工。真实失败和未验状态保留；五容器稳定后按用户要求提交并推送。下方 08:57 的全串行限制按历史记录读取。

<!-- competition-five-image-delivery-20261030 -->
**比赛执行方式更新（2026-10-30 08:57 +08）：**用户要求原 02／03／04 并行会话全部停止，由主控依票据门控逐张串行实现；五个实际运行容器稳定后才重新考虑并行。旧并行段落按历史记录读取，原失败、未验与资源保护门不变。当前状态见[本地票据](../../.scratch/competition-external-runtime/README.md)。

<!-- competition-five-image-delivery-20261030 -->
**比赛交付边界（2026-10-30）：**用户明确最终提交五个镜像供赛方部署，其他文件自行放入硬盘；业务代码、前端、项目脚本、配置、模型和持久数据按既有外置方案挂载，镜像只保留确需内置的启动和运行内容。镜像交付数量与本机保留的停止容器对象分别计数；本机预演不应让已确认退出的诊断对象占用运行并发名额。原五容器运行限制、实际身份和资源保护仍须验证，赛方对象统计口径待核。五个实际镜像尚未验收。详见[运行决定](specs/competition-runtime-plan-20261029.md)。

<!-- parallel-runtime-gate-reform-20261030 -->
**并行门控更新（2026-10-30）：**用户要求避免整票阻塞拖慢并行。各票准备与实现按实际输入和文件归属提前开展，真实运行等待该操作所需环境、接口和资源；原票依赖保留为关票前置，真实容器、非 root、五容器、GPU 释放及业务验收不降低。主控协调单重任务、保护服务、文件与 Git；不得将准备、替身或软件测试当通过。详见[实施说明](specs/competition-container-external-runtime-20261029.md)与[本地票据](../../.scratch/competition-external-runtime/README.md)。

<!-- parallel-runtime-ticket01-20261029 -->
**本次外置门控与并行决定（2026-10-29）：**01准备材料已发布至`7bfa3c60ac9ed4e474cb79c6b2e1c3a2df755d7b`并经独立复核通过。选定四常驻职责加固定GPU容器，关系库沿用同版H2 TCP持久服务，全部容器内使用具名`consense` UID/GID10001:10001；方案与实际资产保护范围见[运行决定](specs/competition-runtime-plan-20261029.md)和[登记](testing/competition-protected-assets-20261029.md)。用户授权02／03／04及后续依赖允许的票据采用多主会话各带子智能体并行；主控统一票据门控、共享文件分工、Git整合和看板，真实启动共用一套环境及GPU准入，不各拉全栈。接近上下文上限时先等子智能体收尾、写handoff并启动接力会话；准备通过不代表后票业务或模型通过。

<!-- local-docker-nonroot-20261029 -->
**容器执行最新决定（2026-10-29）：**用户确定使用 Docker，赛方限制容器内进程不得使用 root；镜像须准备具名非 root 运行账户并记录名称、UID/GID。须对应用、资料／协调、数据库、显卡及初始化等实际运行容器核对实际进程身份、挂载与 GPU 权限；镜像构建／安装阶段与容器运行身份分开记录。本机先前 Podman 试验仅为探索，不代替 Docker 实测；此要求不额外规定 Docker daemon 必须 rootless，平台细则仍待实证。

<!-- local-qwen-placeholder-20261029 -->
**本机 Qwen 权重最新决定（2026-10-29）：**用户明确本机不再放置 Qwen3.8 27B 真实权重，使用明确标识的假文件占位；占位文件不能由 vLLM 加载为真实权重，也不能证明真实 Qwen 推理、计数、质量或业务结果。本机可用明确标记的兼容 API 协议替身检查接线、逐段输出、停止及持久化；真实 Qwen／vLLM 和 H800 赛方环境另记待验证。稳定 OCR、embedding 和 rerank 仍须在本机真实容器加载已采用权重并推理；真实持久数据库及其余本机运行／恢复要求不变。下方同日较早记录中关于本机真实 Qwen 权重的要求以本条为准。

<!-- local-container-rehearsal-20261029 -->
**LLM 接入决定（2026-10-29）：**赛方继续沿用现有 Qwen 客户端和兼容 API，以外置配置接入自部署 vLLM；本机先按上方决定以明确标识的协议替身验证接线。vLLM 已选定，不重新选型或预先重写协议；真实 Qwen 接口兼容、模型名、认证和必要预算仍须实际验证。

**本机实机预演与票据（2026-10-29）：**本机按比赛约束完成真实容器试运行：外置业务／前端／Python／配置、实际持久数据库与稳定 OCR 及检索权重须真实拉起并跑通受影响业务；Qwen 按上方最新决定使用占位和明确标识的协议替身，真实 Qwen 推理另记未验。镜像内外路径、权限、接口、逐段输出、停止、持久化、换版和恢复在本机验证；除明确的 Qwen 协议替身外，不能用宿主直接进程、内存库或健康检查代替。先清点并保护活动服务和数据，用一致性副本预演；本机硬件与 H800／赛方平台差异如实另记，不能冒充通过。完成条件见[实施说明](specs/competition-container-external-runtime-20261029.md)，执行依赖见[本地票据](../../.scratch/competition-external-runtime/README.md)。历史未完成任务仍作废。

<!-- external-app-deployment-20261029 -->
**本次冻结基线与历史任务（2026-10-29）：** 用户明确以本次调整前的最后完整提交 `8a40dfcca04730ba7b40cdefb36b596a37bbcb53` 为冻结基线，保留该提交作为可回溯的完整比较依据；重构可按需移动或修改实现，但须保护基线已有行为和必要数据。此前未完成的工作全部作废，不再推进，也不是本次重构前置条件；不因此删除历史文档、原件、数据或证据。本次只开展现有代码外置及用户确认的必要配套，不恢复旧目标；本次新引入的功能退化仍须处理。镜像和容器尽量最小化，能外置的都放硬盘，确实不能外置的运行时或依赖才留在镜像内。具体见[实施说明](specs/competition-container-external-runtime-20261029.md)。

**本次改造范围与扫描澄清（2026-10-29）：** 用户明确，本次主要将现有业务代码、前端和需迭代脚本从镜像剥离，配置文件及必要日志为配套；在不影响原有功能、数据流与接口、且任何时刻不超过 5 容器的前提下只做必要接线。镜像和容器需要扫描，硬盘文件可以直接上云；旧记录将扫描笼统写为适用于所有上传文件的部分按本条更正。项目说明文档不搬到比赛环境，继续在本地与远端仓库维护；程序实际读取的业务资源须保留。文件大小限制适用范围仍需核实。详见[实施说明](specs/competition-container-external-runtime-20261029.md)和[文件与相对路径清单](specs/competition-file-layout-20261029.md)。

**部署拆分入口（2026-10-29）：** 业务源码、前端及发布文件和配置放持久盘，容器承载必要运行环境，模型、数据库及来源等状态另行持久化。用户确认比赛业务大模型为团队自行在 H800 部署的 Qwen3.8 27B；现场有 48 小时调试代码和产出最终结果，允许受控短暂停机。思考维持关闭、并发沿用现值，OCR 沿用当前已采用的稳定实现；数据流、接口、功能保持，任何时刻容器不超过 5 个，补充可排查的持久日志。要求与验证口径见[实施说明](specs/competition-container-external-runtime-20261029.md)，已实现的 App 外置第一步与未完成项见[部署检查点](testing/external-app-deployment-20261029.md)；Python 外置、固定 GPU worker 与目标环境验收仍未完成。此条不改变 OER 原件范围或质量门，也不证明模型具体版本、运行效果及目标验收。

<!-- drafting-project-scc-authority-20261029 -->
**Drafting 项目版次决定（2026-10-29）：** 用户已决定，本次项目以当前上传的 Word SCC 为准逐项对照冲突，NSC 通信事实继续保留；这不代表条号、适用性或付款主体冲突已解决。此决定仅适用于本项目，不推广为其他项目的选版规则。source 25 身份、决定回执及未决事项见[分组验证检查点](testing/drafting-grouped-harness-20261028.md)。

<!-- source-sync-20261029-795e473f -->
**源码同步入口（2026-10-29）：** 截至上海时间约 04:17，已发布源码包含 Drafting 增量来源选择、混合分组／插入点取证、定义审核状态及 SCT 范围修复，以及 Vetting 分组取证和正文选择修复；当时四个 Git 引用均指向 `795e473f797d0c0478baadef6b750cd846dcd139`。具体提交、隔离软件门及其边界见[同步检查点](testing/source-sync-checkpoint-20261028.md)，Drafting 运行及实测见[分组验证检查点](testing/drafting-grouped-harness-20261028.md)。并行会话的后续修改和运行仍在进行，以各自后续回执为准；源码发布或软件测试不等于真实模型、原件质量或业务验收通过。

<!-- vetting-official-baseline-scope-repair-20261029 -->
**Vetting 历史运行检查点（2026-10-29 01:44 上海时间）：** 新 Java 包已启动，完整前端审查正在进行，实质结果尚未验收。运行身份、实际输入观测和未决事项见[同步检查点](testing/source-sync-checkpoint-20261028.md)及其所列本地回执；后续状态以更新的运行证据为准。

**Vetting 最新交接（2026-10-29）：** 赛方样例／清单、实际原文及既有报告的逐项对照已有有界基线，样例中有存疑、排除和无法核实的事项，不能直接作为模型答案或准确率。四条混合合同／定价清单的提示词范围说明和指定正文选择均已源码修复并通过组合软件测试；该检查点记录时的运行包尚未包含这些修复，后续运行状态以实际运行记录为准。Drafting 与 Vetting 联合源码的 52 套件、662 项隔离软件回归通过，见[同步检查点](testing/source-sync-checkpoint-20261028.md)；模型遵循、完整审查和业务验收仍未通过。对照口径见[范围检查点](testing/vetting-official-baseline-and-scope-repair-20261029.md)，正文选择及组合测试边界见[正文选择检查点](testing/vetting-clause-context-priority-repair-20261029.md)，原件与逐项证据保留本机；下方 Candidate22 是此前运行和导出检查点。

<!-- drafting-grouped-harness-current-20261028 -->
**Drafting 当前入口（2026-10-28）：** 版次基线、分组、增量取证与人工审核的规则见[实施 spec](specs/drafting-harness-baseline-first-20261027.md)，最新实际验证及失败见[分组验证检查点](testing/drafting-grouped-harness-20261028.md)；源码同步与隔离测试的进行中状态见[同步检查点](testing/source-sync-checkpoint-20261028.md)。已记录的单 NTT 续跑覆盖来源事项不等于图谱已确认或语义正确；人工范围、条件与取值来源经保存和续跑保留，但 SCT、SCC、项目通信及三份 Word 的完整端到端验收仍未完成。后续实测以该检查点最新记录为准，旧运行记录按各自时间读取。OCR 替代调查仅为研究，未证明真实 GPU 性能或质量，不改变现有路由，见[比较](research/unlimited-ocr2-oer-comparison-20261027.md)及[显存评估](research/unlimited-ocr2-sl-16gb-assessment-20261027.md)。

<!-- vetting-candidate22-english-records-current-20261028 -->
**Vetting／Advice 检查点（2026-10-28）：** Candidate22 的 English JSON 与 PDF 已通过前端实际下载和限定范围的文件检查；导出来自先前未完成的审查，不能作为完整实质审查通过。Advice 的两轮回答仅按记录范围核对。赛方清单／样例、2b 原文与现有报告的逐项对照仍在进行；样例亦须按原文复核。来源变更、软件检查、实际导出及未决事项见[英文导出与 Advice 检查点](testing/oer-workflow-english-records-checkpoint-20261028.md)；完整逐项证据留在本机 `.local/vetting-official-comparison-20261028/`。下方 Candidate20c 的运行和失败为历史，不能覆盖 Candidate22 的记录；Candidate21／23 属于独立候选，不自动计入当前源码或部署。

<!-- vetting-candidate20c-rag-admission-current-20261028 -->
**Current status (2026-10-28, candidate20c source-context restoration):** Java PID 36200 started at 21:40:15.2242740+08:00 with the retained 10g heap and 49 arguments; its JAR SHA-256 is `0345070496334db385486a4fe689e75f1dbc0357b6bc01be020369853034d577`. The guarded Java-only restoration preserves the database, indexes and protected Native/OER, SL, Vite and independent Drafting services. Candidate20c fixes the actual Native18 conditional-header mismatch: an absent `X-Source-Sha256` header is permitted, while a present header and all other identity, freshness, stream and body checks remain verified. The exact tested closure has 151 distinct authored cases across 15 suites with zero failures, errors or skips; packaging reuses that evidence, and the earlier 490-case gate is not counted as a fresh 20c run. The parent restored the complete project scope, saved SL and old report through the embedded browser, observing zero automatic canonical GET requests during that restoration. The single explicit same-PRE-unit read (document 40 / VT-026) returned HTTP 200 in 48,874.281 browser-observed milliseconds with 4,512 encoded bytes, and the exact numbered line 15 was visible; canonical GET counts on reload, drawer open, explicit click and literal expansion were 0/0/1/0. The other two citation contexts were not requested. Correct raw hits, source display and task completion do not prove that the LLM admitted the right contract text: RAG-to-model admission and substantive full review remain unaccepted. The single fresh English JSON export returned HTTP 200/business code 4300 with no file: its third main batch of 32 segments (7,464 characters) and one repair each produced an empty array with finishReason=stop, zero reported reasoning characters and a 16,384-token allowance. The first two main batches and their four-segment rechecks succeeded, retaining 64 newly valid cached segments; the older 19:51 two-segment failure remains a separate incident. Fresh PDF export/layout is not newly accepted. Candidate21 work is separate and is not included. See the [RAG admission and source-context checkpoint](testing/vetting-rag-admission-checkpoint-20261028.md). Earlier status blocks below are retained history.

<!-- vetting-candidate18-runtime-current-20261028 -->
**Current status (2026-10-28, candidate18 runtime and raw retrieval):** Java2904/18186,Vetting OER47164/18185 and Advice OER43704/18189 now run the combined repairs on the retained database and indexes; independent Drafting,SL and Vite remain protected. The Java JAR SHA-256 is `654b71b5be9440e90304091eb75cddcd8c9ad9a6cf44eafd7469f71b0a0e4928`,and135 affected packaged classes match fresh compiled bytes. The final Java gate has810 executed passes and one existing optional skip across47 suites; the native gate has84 passes and one existing optional skip,and two retained-index signature-header checks pass. A fresh embedded-browser search on all33 selected text sources and saved SL2022 Batch2 revision1 repeated the exact210-character Appendix U direction query with All selected project documents. It completed in168,240 browser-observed milliseconds; the results now include the actual APU page3 reference-only paragraph,the SCT non-contract-reference paragraph and varied PRE text,with one repeated APU page header rather than the previous ten identical headers. This passes the sampled raw-retrieval diversity/relevance regression only: final model-input completeness,all27 review directions and legal finding quality remain unaccepted,and no new paid full review was started for this check. The isolated repairs address authorized required-source selection,repeated-header result diversity and bounded .P,named SCC and four-digit PRE clause context while preserving actual roles and source identity. A new complete 33-source/27-direction review started once through the frontend at18:39:46.990,run `77450d19-f3a4-4eca-889c-8444489a6a22`; it is ongoing and unaccepted,with full payload probes disabled. Preserve that run during source-only publication work. The earlier candidate16 run remains a failed useful-review result:22 initial submissions,3 failed packets,5 unsubmitted directions,zero accepted semantic findings,two rule leads,1/33 documents reached and all27 topics needing follow-up after approximately58.5 service minutes. The old-Java intermediate recipe-drift failure is retained separately; the fresh Java18 search succeeded. Earlier English JSON/PDF export and descriptive Advice successes do not establish complete review or fresh multi-round flowchart acceptance. The sole test LLM remains qwen3.8-27b with explicit enable_thinking:false. Exact LF publication bytes have a separately checked compatibility union,which is source-only evidence rather than deployment proof. Earlier observations below are retained history.

<!-- vetting-progressive-evidence-current-20261028 -->
**Current status (2026-10-28, stage localization):** Live candidate10 completed dispatch of all 27 directions but failed useful-review acceptance: 3/33 documents reached, two rule leads, two model suggestions, two call/schema failures and all 27 topics still requiring follow-up. Its JSON export failed the bounded language-call plan before dispatch. Its real 103-page English PDF was downloaded, but sampled long business rows clip or overflow. Complete-scope Advice returned nine relevant citations while incorrectly asking unrelated incorporation facts and mentioning an unrequested flowchart. Candidate14 repairs the identified context, validation, intent and export defects; 507 executed software checks passed with one existing optional skip, and 19 source/test paths were adopted with exact predecessor hashes. Candidate14 is not running yet. The next candidate adds bounded stage/count/reason receipts while full payload/file probes remain disabled; identify the exact failing stage before targeted repair or any repeat full run. Preserve the original database/indexes, 33 text sources, two drawing exclusions, saved SL selection and independent Drafting. The sole test LLM remains qwen3.8-27b. The user accepts up to one hour; the scheduling allowance is 55 minutes with finite caps of 216 preflights, 108 answers and 324 total reservations. See the [progressive evidence checkpoint](testing/vetting-progressive-evidence-checkpoint-20261028.md). Earlier status blocks are historical.

<!-- advice-session-flowchart-current-20261028 -->
**Current status (2026-10-28, Advice and full-review follow-up):** Real Qwen Q1.6 and a contextual follow-up displayed two saved diagrams; browser refresh, scope separation, readable zoom and label corrections passed. Candidate08 full 2b acceptance failed: the first terminal observation was 31.83 minutes, seven of 27 directions were submitted, 20 were unsubmitted, zero semantic findings were accepted and two rule leads remained. The agent then directly replaced Vetting OER with candidate09-native and Java with candidate09-java, preserving the database/indexes. The new runtime removes repeated full-field quotation loading and accelerates exact canonical array digests; 146 Java, 100 native and three actual-index signature checks passed separately. New complete-scope browser verification is underway. The earlier native-confirmation incident remains unrecovered, complete-review acceptance is open, and diagram legal accuracy is unverified. See the [session and flowchart checkpoint](testing/advice-session-and-flowchart-checkpoint-20261028.md).

<!-- oer-workflow-current-evidence-binding-20261028 -->
**Current runtime status (2026-10-28):** Complete project search succeeded in the embedded browser for 33 selected text documents. A subsequent full 2b review ended after an observed 25.8 minutes with 0/33 documents reached by accepted semantic review, seven directions submitted and 20 not submitted. A reproducible JSON-copy identity mismatch rejected exact quotations; its repair, a missing-field repair hint and a comma-boundary attribution fix passed focused software checks and are packaged but not yet running. The embedded ledger now shows readable error summaries. See the [evidence-binding checkpoint](testing/oer-workflow-evidence-binding-20261028.md). Full review, Advice and export acceptance remain open.

<!-- oer-workflow-current-runtime-adapter-20261028 -->
**Current runtime status (2026-10-28):** The candidate03 Java and Vetting OER have started on the existing state. Full-project frontend search failed first because the prepared adapter targeted an older index predecessor. The corrected candidate01-to-candidate03 adapter passed a software check against the actual saved index signature and was installed in Vetting OER. A second frontend search was stopped by the Java process's previously invalidated in-memory receipt before checking the corrected adapter. A same-package Java restart is prepared; no new project retrieval or complete review has yet passed. One selected-edition SL frontend search returned ten attributed results and opened a clause source. See the [query bottleneck checkpoint](testing/oer-workflow-query-bottleneck-checkpoint-20261028.md).

<!-- oer-workflow-current-query-bottleneck-20261028 -->
**Current status (2026-10-28):** The latest complete 2b frontend review remains incomplete: 0/33 documents reached by accepted semantic review, with 25/27 directions not submitted before the scheduling deadline. The running Java package is the earlier query-budget candidate, not the newer isolated candidate. Measured project retrieval repeatedly processes a 535 MiB index metadata file; one recorded request took 66.4 seconds, including 18.0 seconds in metadata, 22.1 seconds in reranking and model switching, and approximately 17.5 seconds after the retrieval completion event. These costs make full direction coverage within 30 minutes unproved. The isolated Java candidate includes project and SL evidence ordering, over-budget fallback, contradictory-assessment handling and reason-only rejection logging; its software gate passed 114 tests. The isolated OER candidate compacts the journal and limits structural reconstruction to candidates and related members while retaining full-scope index planning. Its combined software gate ran 97 tests with one skip, and a separate 12-test integration gate passed. Neither candidate has been deployed or verified against the retained live indexes. The replacement scripts passed read-only preflight and simulated rollback checks; real startup, rollback and frontend acceptance remain unverified. Actual rejection details for two earlier records remain unknown. See the [query bottleneck checkpoint](testing/oer-workflow-query-bottleneck-checkpoint-20261028.md). No new paid review or frontend business acceptance is claimed.

<!-- oer-workflow-current-directional-review-20261027 -->
**Current status (2026-10-27):** The directional Vetting, source-binding, partial-failure and SL-selection repairs are source-adopted and pass a combined software gate. The guarded Java replacement was not executed because memory headroom failed. At 14:09 the earlier Java, Vetting, Advisory and separate Drafting listeners were no longer present; this task did not stop them and their exit cause is being checked. The previous real full-scope run remains 0/33 semantic documents reached. No new frontend business acceptance is claimed. The 2d sample has been independently indexed against originals at 88 numbered positions, with sample errors and uncertain conclusions preserved. See the [directional review checkpoint](testing/oer-workflow-directional-review-checkpoint-20261027.md).

<!-- oer-workflow-current-stage45-substantive-audit-20261027 -->
**Current status (2026-10-27):** The user accepts processing within 30 minutes and prioritizes substantive completeness and accuracy. Stage45 is running on the original database and indexes. Its full 33-source Vetting read all 24,831 origins, but ended with three rule findings, zero semantic findings, 0/33 documents reached by semantic review and 48/48 source requests pending. An unsupported attribution in one model record rejected the complete packet. The 2d sample supports two related review directions, although one is only a precision suggestion and one was incompletely assessed; the third finding is a confirmed blank-form placeholder false positive. All three rule findings lack usable frontend source location. A full-scope Advisory question completed without citations, asking for project incorporation despite source text supporting a conditional description. A 64-page English PDF was actually downloaded and checked for tested scripts plus five visual pages, but substantive report acceptance failed. Independent per-item comparison of 2d review directions and example comments against 2b originals, and of 2e questions against originals, is underway; do not treat sample answers as infallible. No 2d/2e answer material enters model input. Preserve the two excluded drawings, saved SL selection, real failures, original sources, database, indexes and independent services. See the [Stage45 checkpoint](testing/oer-workflow-stage45-deferred-text-checkpoint-20261027.md).

**Current evidence workflow (2026-10-27):** Review in multiple bounded rounds by relevant direction, clause and source. Initially provide the model only the relevant text and necessary human-readable source identity; provide additional context or other sources when a concrete evidence need is identified. Persist usable findings and explicit pending or insufficient-evidence states between rounds. Do not require a single model call to solve the whole package, and do not repeatedly send the complete corpus, all checklist directions or unrelated fields as evidence. Preserve source validation at the actual trust boundaries and the distinction between reading, semantic review and completed coverage. The user accepts processing within 30 minutes; substantive workflow completeness is the current priority.

**All earlier status blocks below are historical.**

<!-- oer-workflow-current-stage44-20261027 -->
**Current status (2026-10-27):** Stage44 runs Java19228/18186 with the original10GiB heap; native Vetting45372/18185, Advisory41064/18189, independent Drafting7756 and the original database/index state are retained. A complete33-scope frontend L10Pro question returned nine citations in230.632service seconds after Ask and276.935seconds after page reload, with warm native readers and readiness complete before Ask. The real request retained10ranked text views from3sources with zero native semantic preparation/scan and no explicit project supplement. Core NTT2(c) was independently checked through the complete original, and manual readable-session selection restored the saved answer. Automatic route/locale restoration is not accepted. One application repair was caused by a nested citation missing from its section citation list, not proven empty output or thinking/context exhaustion. The initial model entity remains66,379bytes; the measured reduction concerns local preparation, not a smaller prompt. Affected software gate:251executed passes/6explicit historical replay skips/0failures/errors across20suites. Previous full Vetting remains partial28/33 with three rule findings and zero accepted semantic findings; no new full-review/export pass is claimed. A slower all-scope catalog prototype was rejected. The next isolated Vetting candidate defers complete closure while retaining explicit requested-ID proof. Overall speed, complete coverage, fresh OCR uploads and all-six-SL-edition acceptance remain open; quality tuning stays deferred. All new files remain onD; CPU OCR18190 stays absent. Sole LLM is qwen3.8-27b and savedSL is2022Batch2revision1. The user also authorized the six-path newer Drafting parents for public source publication; scoped exact-main delivery remains separate. See the [Stage44 checkpoint](testing/oer-workflow-stage44-ranked-text-checkpoint-20261027.md). The goal stays active.

**All earlier status blocks below are historical.**

<!-- oer-workflow-current-stage43-20261027 -->
**Current morning status (2026-10-27):** Stage43 runs Java51080/18186, native Vetting45372/18185 and Advisory41064/18189 with the original10GiB heap and database/index state in place. The independent Drafting task replaced its own process with7756 during startup; the original protection failure remains saved, and read-only reconciliation confirmed all already running owned processes with zero extra starts/stops. Complete33-source Vetting scanned all24,831origins but ended partial:28/33documents reached, three rule findings, zero accepted semantic findings and26/96requests unprocessed. Native preparation203.377seconds and scan95.109seconds are slower than Stage42; speed is NOT accepted. Fresh complete-scope L10Pro Advice succeeded with eight citations in431.536service seconds including readiness; core NTT2(c)/SCT text was independently checked through the frontend, and saved reload passed. The actual new64-page English PDF downloaded after07:30 and passed whole-file script plus five-page visual checks, retaining the labelled translated note and incomplete coverage. Real remaining costs include repeated actual-byte proofs behind canonical304, whole11,255-origin preparation for10ranked hits, eager expected parents/incorporation context and overlapping readiness catalogs. Isolated successors remain unaccepted; quality tuning stays deferred. Java279/24 and native62 are separate passing software gates. Sole real LLM is qwen3.8-27b; savedSL2022Batch2revision1 and two drawing exclusions remain. CPU OCR18190 stays absent; fresh uploads and all-six-edition acceptance remain open. User-approved reviewed source was published to the existing public repository at cb081ed0253a0f7c7e28397f7db7e12d5905e568; the new16Stage43source paths and checkpoint are separate uncommitted work. All new artifacts remain onD, independent Drafting changes are preserved and the goal stays active. See the [Stage43 morning checkpoint](testing/oer-workflow-stage43-morning-checkpoint-20261027.md).

**All earlier status blocks below are historical and retain their original acceptance boundaries.**

<!-- oer-workflow-current-stage42-20261027 -->
**Current status (2026-10-27, after Stage42 frontend checks):** Stage42 runs Java8176/18186 with the original10GiB heap, native Vetting9876/18185 and Advisory49100/18189. Only the three owned components were replaced; original database/index state and six protected listeners remain preserved. No additional Drafting restart was performed by this task; CPU OCR18190 remains absent. Complete33-source Vetting scanned all24,831origins: native scan124.230 to69.064seconds and Run-to-scan-finalization297.252 to238.145seconds compared with Stage40, while native cold preparation remained152.416seconds. The partial result retains three rule findings, zero accepted semantic findings,0/33semantic documents reached and96/96requests unprocessed. Two nonempty valid JSON replies omitted required evidence; this is confirmed schema mismatch, not proven context exhaustion. Fresh complete-scope Advice actually entered selected-proof admission for3sources/10views, then FAILED at the model-call boundary431.697seconds after Ask; prior page readiness is excluded. Exact HTTP/timeout/provider cause is unavailable because existing safe logging retained only BizException. No new complete answer/citation acceptance exists. The actual new64-page English PDF downloaded onD and passed whole-file script plus visual pages1/4/5/6/64; the labelled translated note and incomplete coverage remain visible. A byte-identical copy is in the user-confirmed task download directory. Overall speed and substantive coverage remain unaccepted. The13 adopted paths have128-case coherent Java and separate native41/11/3 passing gates; historical residuals remain separate. Safe model-failure classification and remaining cold full-unit/temporary-parent costs are next; quality tuning stays deferred. Sole real LLM remains qwen3.8-27b and savedSL2022Batch2revision1. Independent Drafting dirt and all failures are preserved; all new files remain onD. The goal stays active. See the [Stage42 checkpoint](testing/oer-workflow-stage42-checkpoint-20261027.md); all earlier snapshots below are historical. Scoped Git publication is recorded separately.

<!-- oer-workflow-current-stage40-20261027 -->
**Current status (2026-10-27, after Stage40 frontend checks):** Stage40 runs Java40844/18186 with the original 10 GiB heap; native Vetting30756/18185 and Advisory29436/18189, all six protected services and original database/index state are retained. Full33 Vetting actually entered compact preparation for33/33 sources in19.890 Java seconds after the foreign-latest-binding repair. The complete24,831-origin scan finalized297.252 seconds after Run; the task ended with three rule findings and28/33 documents reached within a470.331-second observation bound. Zero semantic findings were accepted;26/96 source requests remain unprocessed. No OOM was observed. Fresh full33 Advice returned five citations within a384.736-second saved observation bound; the core Envelope2/SCT5(4) answer was checked against the complete original, and manually selecting the saved session after reload restored the answer and citations. The actual new65-page English PDF downloaded on D and passed whole-file script plus five-page visual checks, including the labelled English translation of a Chinese note. Earlier Stage39 cache observations were137.743 to28.486 renderer-ready seconds, not exact download/provider time. Current focused Java28 cases and lifecycle35 source/artifact cases passed; inherited294/9 and609/19 failures remain separate. Overall speed and full substantive coverage remain unaccepted. An eager unused pre-model locator load is confirmed and a successor remains isolated. CPU OCR18190 stays absent; sole LLM is qwen3.8-27b and saved SL is2022 Batch2 revision1. All new task files remain on D. Fresh uploads, complete all-version SL acceptance and parser quality remain open; the goal stays active. Exact main publication is recorded separately from this runtime checkpoint. See [Stage39/40 checkpoint](testing/oer-workflow-stage39-40-checkpoint-20261027.md).

**Stage38 and earlier runtime observations below are historical and are superseded by this entry.**

**Storage policy (2026-10-26):** Use D: for new build outputs, temporary files, caches, logs, runtime evidence and acceptance downloads. Existing C: tool installations may be read. Preserve active files and services; create no new C: build aliases or output directories. Any existing alias must resolve to D: before further use.

<!-- oer-workflow-current-stage38-20261027 -->
**Current status (2026-10-27 02:25 Asia/Shanghai):** Stage38 is running on Java27936/18186 with the original10GiB heap, Vetting30756/18185 and Advisory29436/18189. Its new full33-source frontend review FAILED after678.200logged seconds on unsupported model source-clause attribution, after all24,831origins completed their scan. Source intervals totaled184.428seconds, including161.838binding seconds; the compact preparation path did not enter, so no speed improvement is accepted. The nonempty model response and failed packet remain saved; the frontend reports0/33published review coverage and96/96source requests unprocessed. No rerun or new report export was submitted. Database/index state and all six protected services remain preserved; CPU OCR18190 remains absent. A scalar admission/header successor and typed rejected-output partial-result repair are isolated. The108-case English segment-cache repair is source-adopted but not running. The next replacement is Java-only. All new task files remain onD; the last delivered main is1e703b232e87431988f19be22e08a00ac0a00f05. Overall speed, substantive coverage, fresh OCR uploads and parser quality remain open; the goal stays active. See [Stage38 checkpoint](testing/oer-workflow-stage38-compact-preparation-checkpoint-20261027.md).

**Stage37 and earlier runtime observations below are historical and are superseded by this entry.**

<!-- oer-workflow-current-stage37-single-parse-20261027 -->
**Current status (2026-10-27 01:25 Asia/Shanghai):** Stage37 remains live on Java49712/18186 with the original10GiB heap and native35940/18185 plus41996/18189. New complete33-source frontend review, cited Advice, complete originals, saved restoration and actual English PDF download have reached their stated checks. The review scanned24,831origins in25batches and reached32/33documents with three rule findings; zero semantic findings were accepted and6/96source requests remain unprocessed. Scan finalization took439.739seconds versus514.843seconds in the prior uncontrolled trial; the late959.077-second terminal observation is not exact processing time. The new L10Pro answer completed in196.895service seconds with five source-checked citations. The real D download is65pages/253,197bytes; full-file script checks and five selected visual pages passed. The visible retained download link needs no extra model/render request. Overall speed, substantive coverage, fresh OCR uploads and parser quality remain open. Six protected services, original state and earlier failures remain preserved; CPU OCR18190 stays absent. A compact normal-preparation successor is isolated, not deployed. The goal remains active with soleqwen3.8-27b and savedSL2022Batch2revision1. See [Stage37 checkpoint](testing/oer-workflow-stage37-single-parse-checkpoint-20261027.md).

**The Stage36 and earlier runtime observations below are historical and are superseded by the Stage37 entry.**

<!-- oer-workflow-historical-stage36-recovery-20261026 -->
**Current status (2026-10-26 23:27 Asia/Shanghai):** Stage36 is running on Java5436/18186 with the original10GiB heap, Vetting31980/18185 and Advisory31884/18189. Its startup used zero stops and reused database/index state in place; the six protected services, including independent Drafting38424/18086, were preserved. CPU OCR18190 remains absent and outside recovery. Fresh complete33-source Advisory reached cold readiness within a153.853-second observation bound, then returned the source-verified Envelope2/SCT5(4) answer with two distinct citations; Java completion was152.426seconds after Ask, and saved restoration passed. Fresh full33 Vetting scanned all24,831origins in25batches but ended with28/33documents reached and three rule findings, within a743.925-second observation bound. Its semantic ledger records one issue assessment, two incomplete-context assessments and one rejected evidence item; no semantic finding was accepted. The single actual PDF export FAILED before rendering after110.729seconds because language recheck rejected opaque coded filenames as undetermined language. No new download or report visual pass exists. Isolated source-parse and coded-filename fixes are being combined; they are not deployed. All new task writes remain on D. The user-confirmed D browser download directory still awaits verification by an actual successful download. The goal stays active; overall speed, substantive coverage and parser quality remain unaccepted. See [Stage36 recovery checkpoint](testing/oer-workflow-stage36-recovery-checkpoint-20261026.md).

**The Stage35 running-state observation below is historical and is superseded by the current recovery entry.**

<!-- oer-workflow-current-stage35-20261026 -->
**Current status (2026-10-26 18:21 Asia/Shanghai):** Stage35 Java33560 and the preserved native24708/35260 are live. The tested complete2b interaction chain passed through the embedded frontend: full33 Vetting, actual68-page English PDF download, full33 cited Advice, both complete originals and saved reload. Advisory service completion was152.445seconds, with a209.908second browser observation bound. Native semantic preparation improved320.156→136.035seconds and click-to-scan finalization666.037→530.893seconds. Vetting still reached32/33documents with5findings and incomplete substantive coverage; its first terminal observation bound was815.865seconds. Concurrent cold receipt invalidation and same-scope frontend request duplication are repaired and software-tested; the actual acceptance frontend copy is synchronized. Overall speed, full review coverage and a repeated report table header remain open. Database/index state stays in place; parser-quality work remains deferred. See [Stage35 checkpoint](testing/oer-workflow-stage35-checkpoint-20261026.md).

**The earlier runtime checkpoints below are historical and are superseded by the Stage35 entry above.**

<!-- oer-workflow-historical-stage33-running-20261026 -->
**Current status (2026-10-26):** Stage33 Java41208/native40500+32436 are live. Full33 Vetting ended with4findings,32/33documents reached; the real67-page English PDF downloaded and selected visual/text checks passed. Two different full-scope Advisory questions returned cited source-supported answers; full originals and saved reload passed. Observation bounds are not exact processing times. Complete review coverage and acceptable overall speed remain unaccepted. A coherent cold-prepare reduction is isolated after175native cases/module; the Java bundle is also addressing cold recovery of an already-existing Advisory index before full snapshot hydration. Database/indexes remain in place. Git delivery and next-bundle browser measurement remain pending. See [Stage33 checkpoint](testing/oer-workflow-stage33-checkpoint-20261026.md).

<!-- oer-workflow-current-stage33-20261026 -->
**Current status (2026-10-26 15:32 Asia/Shanghai):** Final combined03 is source-adopted and sealed after433 Java cases and118 native cases/module. Stage33 native readers are started, but business Java startup was refused by the original memory reserve: OS free commit was14.12GiB while the protected independent Drafting process used61.40GiB. No Stage33 business request has been submitted. Database/index state is retained in place; protected services are unchanged. A controlled Drafting restart requires the user's separate decision. Complete coverage, acceptable speed and actual PDF export remain unaccepted. See [Stage33 checkpoint](testing/oer-workflow-stage33-checkpoint-20261026.md).

<!-- oer-workflow-current-stage32-20261026 -->
**Current status (2026-10-26 15:00 Asia/Shanghai):** Stage32 full33 Vetting reached a bounded terminal result without OOM:28/33 documents reached,three findings; complete coverage and speed remain unaccepted. Actual Word download, automatic Chinese-note translation, saved review restoration and a cited full-scope Advisory answer/original/reload path passed their stated checks. Both PDF attempts failed: external renderer source-load failure, then provider indeterminate-language decisions on eight English filenames. The operation-owned stream successor passed27Java suites/431cases and118native cases/module but is not live; the English recheck contract repair is pending a final coherent package. Existing database/indexes/protected services remain in place; quality tuning and Git delivery remain pending. See [Stage32 checkpoint](testing/oer-workflow-stage32-checkpoint-20261026.md).

<!-- oer-workflow-current-stage31-20261026 -->
**Current status (2026-10-26 12:34 Asia/Shanghai):** Stage31 remains live with10GiB Java12540 and combined native Vetting42508/Advisory11708. All latest business attempts are terminal: full-report export FAILED at600000ms without a download; concurrent full33-source Vetting FAILED0/33 during Hibernate CLOB materialization; full33-source Advisory returned a saved nine-citation L10Pro answer within a1181.669-second observation bound, restored after reload, with its core SCT claim independently checked. Speed and complete workflow remain unaccepted. The latest execution order is whole upload-to-export audit and coherent repair FIRST, then combined software checks and serial complete-file browser validation; no new business retry or runtime replacement is started during this repair. Source-free English wrapper changes are adopted after67 focused cases, runtime pending. Whole-flow Java/native/frontend candidates remain isolated. Database/native indexes and protected services remain in place. Main is dirty and not delivered. See [Stage31 checkpoint](testing/oer-workflow-stage31-checkpoint-20261026.md).
<!-- oer-workflow-current-stage30-20261026 -->
**Current status (2026-10-26 11:00 Asia/Shanghai):** Stage30 Java39488/18186 and dual13 readers44640/18185 and32600/18189 are running, with the original10 GiB heap and16 GiB commit reserve. The complete35-original project,33 included text sources, saved SL edition and human review fields are restored through the browser. The full-report export rendered DOCX/PDF but FAILED at10:42:08 on missing pinned SL originals; the frontend also exceeded its five-minute download timeout. All six exact official PDFs were restored by11:00:19 with matching bytes/SHA and unchanged catalog/manifest. The final source guard remains intact. Text-first scans, cache64 and trusted app-authored English export changes are root-adopted after focused software gates; the separate combined Java gate/package is pending. Frontend Vetting export uses the existing ten-minute general limit, with other downloads unchanged. No new full33 review/question or successful export is accepted. Main remains dirty, the goal is ACTIVE and quality tuning stays deferred. See [Stage30 checkpoint](testing/oer-workflow-stage30-checkpoint-20261026.md).

**Earlier Stage24 status below is historical.** It does not describe the running Stage27 request or authorize another submission.

<!-- oer-workflow-current-source-adopted-20261026 -->
**Historical status (2026-10-26 07:54 Asia/Shanghai):** Both complete 33-source Stage24 Vetting attempts are terminal FAILED, with 0/33 documents reviewed; no third request was submitted. The complete-scope Advisory session retains a saved cited partial answer observed after 1,854.434 seconds; speed and content completeness remain unaccepted. Candidates 25, 26 and 27 passed 102, 103 and 117 finite executions respectively and are source-adopted, runtime pending. Candidate 27 was adopted at 07:54:12; it scopes the existing publication wait allowance to exact semantic preparation and makes no speed claim. Stage24 and dual11 remain the running versions. Dual12 adapter validation and lifecycle preparation remain pending. Main is dirty and the latest OER changes are not delivered. The goal remains ACTIVE; quality tuning stays deferred. See [checkpoint evidence](testing/oer-workflow-stage24-checkpoint-20261026.md).

**Historical OER workflow snapshots follow.** Their active, pending and under-test statements describe their recorded timestamps and are superseded by the current status above.

<!-- oer-workflow-0730-checkpoint-20261026 -->
**Historical 07:30 checkpoint (recorded approximately 07:29 Asia/Shanghai):** Complete33-source Advisory reached a saved cited partial answer within a1,854.434-second observation bound; overall speed/content remain unaccepted. The first complete33 Vetting run FAILED0/33 with upstream unavailable at671.674seconds; its native preparation nevertheless completed in415.922seconds,95.998seconds later. One frontend follow-on using that finished preparation was submitted at07:29:19.093 and remains pending. Source tracing proves full-corpus preparation precedes the64-item bound and builds member trees that templates discard; this is the next OER reduction to test. Candidate25 is102-case software-green/source-adopted/runtime pending; candidate26 is still under test. Main is dirty; latest OER code is not delivered. The goal stays ACTIVE; quality remains deferred. See [checkpoint evidence](testing/oer-workflow-stage24-checkpoint-20261026.md).
<!-- oer-workflow-stage24-terminal-20261026 -->
**Current 07:30 checkpoint (2026-10-26 approximately 07:11 Asia/Shanghai):** The complete 33-source Stage24 Advisory request reached a saved partial answer with one citation and its original reader. The observed total was 1,854.434 seconds; speed and content completeness remain unaccepted. Reload and explicit saved-session selection restored the answer, scope and SL edition. Read-only index reuse completed without re-encoding, and native retrieval fell from 223.010 to 155.099 seconds across the observed runs. The shared borrowed-close successor passed 102 finite executions and package and is source-adopted, runtime pending. Full Vetting/report/export remains open; quality tuning is deferred. See [current evidence and limits](testing/oer-workflow-stage24-checkpoint-20261026.md).
<!-- oer-workflow-stage24-20261026 -->
**Current 07:30 checkpoint (2026-10-26 approximately 06:40 Asia/Shanghai):** Stage24 Java29524/18186 and dual11 OER are live on the latest closed22 database/state. The94-case Java checked-return fix and36-case ordinary-query reduction are running; exact reviewed source adapters retain existing09 vectors. One full33-source Ask was submitted through the browser at06:39:05.266 in a new saved session and remains active. Readable Rebuild controls,33-source scope, savedSL and soleQwen27B were confirmed. No full33 answer/report/export is accepted yet. Preserve the Stage22 failure; quality remains deferred and the existing goal stays ACTIVE. See [current evidence and limits](testing/oer-workflow-stage24-checkpoint-20261026.md).
<!-- oer-workflow-stage22-20261026 -->
**Current 07:30 checkpoint (2026-10-26 approximately 06:12 Asia/Shanghai):** The complete33-source Stage22 Advisory Ask FAILED in the browser without an answer, observed after 1,972.788 seconds. Its automatic index completed 24,831 parents / 49,674 vectors in 948.287 seconds with a 14.817 MB journal (about 99.1% smaller), but actual retrieval then took 223.010 seconds against a 180-second Java budget; metadata validation alone took 155.967 seconds. The saved session, scope and SL edition survived reload; no retry was submitted. The readable Rebuild control is now browser-verified. Ordinary-query plan reuse and duplicate checked-return removal are isolated successors. Quality remains deferred and the existing goal stays ACTIVE. See [current evidence and limits](testing/oer-workflow-stage22-checkpoint-20261026.md).
<!-- oer-workflow-stage21-terminal-20261026 -->
**Current 07:30 checkpoint (2026-10-26 approximately 05:25 Asia/Shanghai):** The complete 33-source Advisory index completed natively in 958.282 seconds with 24,831 parents and 49,674 encoded vectors, then Java failed at 05:23 during full-entity CLOB hydration. The browser had already failed; no Ask or report is accepted. The active operation is now terminal with no owned-port connections observed. Warm 304 (83 cases per module), rank-before-targeted-hydration (86 cases/package), and diagnostic-journal reduction (8 cases) are software-green and root-adopted, awaiting a controlled successor on the latest Stage21 database/state. Temporary heap capacity will be reported separately. Quality remains deferred and the existing goal stays ACTIVE. See [current evidence and limits](testing/oer-workflow-stage21-checkpoint-20261026.md).
<!-- oer-workflow-stage21-20261026 -->
**Current 07:30 checkpoint (2026-10-26 approximately 04:55 Asia/Shanghai):** Stage21 is live at Java 29356 / 18186 with the same 5 GiB heap and unchanged dual08 OER. The cumulative first-normal conditional read, compact historical binding pagination and ID-only normal source stamp changes passed 71 focused cases without failures, errors or skips; four source/test files are adopted with backups. After browser reload the complete33-document Advisory scope is registered, retains its saved SL edition and Qwen27B, and one full-scope Refresh evidence index is now running. No index terminal or answer is accepted yet. Preserve both Stage20 failures. Quality tuning remains deferred; the same 07:30 goal is ACTIVE. See [Stage21 evidence and limits](testing/oer-workflow-stage21-checkpoint-20261026.md).
<!-- oer-workflow-stage20-sealed-20261026 -->
**Runtime state at 2026-10-26 04:41 Asia/Shanghai:** Both complete-file Stage20 trials are terminal: Vetting FAILED at an observed 681.435 seconds / 0 of 33 reviewed; Advisory source preparation was INCOMPLETE at an observed 476.639 seconds. Both retained distinct CLOB heap failures. Java 47244 was stopped and its latest database and logs sealed; other services remain intact. The existing 07:30 goal is ACTIVE. A combined 68-case software gate is green but held while the ID-only normal-source stamp follow-on is verified; no successor runtime is launched. See [Stage20 evidence and successor boundary](testing/oer-workflow-stage20-checkpoint-20261026.md).
<!-- oer-workflow-stage20-20261026 -->
**Current 07:30 checkpoint (2026-10-26 approximately 04:25 Asia/Shanghai):** Stage20 final04 is live at Java 47244 / 18186 / 5 GiB with dual08 OER. V29 migrated the freshly sealed Stage19 database copy. The actual normal response fell from 294,538,129 to 85,977,240 bytes (70.80947% reduction). Full33-source Vetting advanced past preparation, then FAILED during Hibernate CLOB materialization at an observed 681.435 seconds, 0/19 and 0/33. The precise application query is under focused verification. Complete33-source Advisory preparation was then started once through the browser and remains under observation. First-normal conditional reuse and compact-history reads are isolated successors. Keep quality deferred and the existing 07:30 goal active. See [Stage20 evidence and next actions](testing/oer-workflow-stage20-checkpoint-20261026.md).
<!-- oer-workflow-stage19-20261026 -->
**Current 07:30 checkpoint (2026-10-26 approximately 03:14 Asia/Shanghai):** Stage19 runs candidate04 as Java 19592 / 18186 with the same 5 GiB heap. Its exact seven-file overlay is adopted, and 49 suites / 582 executions / nine conditional skips passed. The complete 2b browser retry nevertheless FAILED 0/19 and 0/33 within a 262.201-second observation bound: the unchanged 294,538,129-byte response exhausted heap while constructing the projection String. Preserve this distinct failure; no report/export passed. The task card is visually readable in RUNNING and FAILED states. Full 2b Advisory shows 33 included documents but is not yet registered. Candidate05 measures 70.80947% passive response reduction, with header compatibility repair, full allocation/connected checks and browser acceptance pending. A separate isolated lane reduces initial Advisory source-reading epochs; quality tuning stays deferred. Stage18b latest DB was sealed/copied; protected services remain intact. The existing reminder is now 07:30. Earlier Stage18b numeric timing fields conflict with ISO spans; use only conservative observation bounds until reconciled. See [Stage19 evidence and limits](testing/oer-workflow-stage19-checkpoint-20261026.md).
<!-- oer-workflow-stage18-20261026 -->
**Current workflow checkpoint (2026-10-26 approximately 02:44 Asia/Shanghai):** The 07:30 goal remains active. All 33 non-drawing 2b originals now have confirmed purposes and usable parse states: 17 parsed, 16 partial, zero failed/pending, two drawings excluded. Full-file GCT, Annex 47 and Appendix H 55 frontend recovery passed. The subsequent complete 2b review FAILED at 0/33 during source preparation: a 294,538,129-byte normal-observed response exhausted Java heap in full UTF-8-to-String conversion. Preserve this distinct failure. Workflow18 passed 502 executions/nine skips and runs as Stage18b. Advisory Refresh returned 4,691 chunks within a 353.047-second observation bound; a different source-checked HOMES question returned a cited correct conclusion within 230.747 seconds, opened its original and survived reload. The task card is now visibly above historical file records. The next priority remains measured response allocation/duplication; its focused candidate is not deployed. See [the Stage18 checkpoint](testing/oer-workflow-stage18-checkpoint-20261026.md).

<!-- oer-workflow-stage17-20261026 -->
**Current workflow checkpoint (2026-10-26 approximately 01:54 Asia/Shanghai):** The 07:30 goal remains active. Through the in-app browser, the complete 35-original inventory now shows 17 parsed, 13 partial, two failed, one identity-pending and two excluded drawings. Complete APB 61/61, APL 3/3, 2b Appendix I 2/2, APU 20/20, AoA 4/4, FoT 9/9 and APZ 6/6 reached PARTIAL; source quality remains unaccepted. Three-original Advisory refresh reached 4,691 chunks after 570.359 seconds to observed readiness. Two different source-based questions reached cited terminal answers; observed bounds were 588.473 and 422.411 seconds, with recorded quality gaps. Preserve the simultaneous CLOB GET heap failure. Scalar status/index availability and remaining fresh-package GET reductions are in isolated successor tests, not deployed. Initial Ask still opens two full source-reading epochs, a separate remaining workload concern. Full 2b review/report and acceptable Advisory speed remain open. See [the Stage17 evidence and failure checkpoint](testing/oer-workflow-stage17-checkpoint-20261026.md). Historical runtime statements below retain their original dates.

<!-- drafting-toc-retained-guidance-20261026 -->
**2026-10-26 Drafting 目录窄修与实际 UI 核验：** 保留指导文字的精确来源 gap 可独立完成目录缓存闭环，heading-flow 仍 UNKNOWN；最终软件 60 通过／2 旧夹具跳过，旧首版 92 项目录经两次真实 LibreOffice 渲染离线 PASS。candidate04 已 rejected，candidate05（109）已部署；F360–F364 对指定新 SCC 保存修订实际完成前端目录 PASS、身份核对与下载，后续整体业务 E2E／范围和条件校核仍未完，不能沿用该修订 PASS。详见[修复、真实 UI 与验收边界](testing/drafting-toc-retained-guidance-20261026.md)。

<!-- drafting-baseline-restore-20261026 -->
**2026-10-26 Drafting 最新实施约束：** 保留现有原子能力拆解，在其结果上增加固定变量匹配还原；复用原关系核对轮次形成未确认对应建议，人工确认后向目录和取值识别提供规范定义。原子 ID、来源、条件、当前修改目标与独立采用值保留；歧义、未匹配和未执行单列。固定图谱条件及旧位置只供核对，不自动变成当前模板执行授权。详见[匹配还原与验证边界](testing/drafting-fixed-variable-restoration-20261026.md)。

**Current execution goal (2026-10-25 23:57 Asia/Shanghai):** The checkpoint is now **2026-10-26 07:30 Asia/Shanghai**. Prioritize a complete, usable frontend workflow and lower evidence weight: start with clause text and minimal source identity, then disclose additional context only for a concrete evidence request. Reduce redundant full-source reads, transfers, fields and heavyweight checks before answer/parser-quality tuning. Do not fixate on Q1.4. Independently judge questions against original sources before comparing 2e, whose answer can also be wrong. The [07:30 goal](specs/oer-workflow-goal-20261026-0730.md) supersedes earlier execution priorities; material roles and preserved failures remain authoritative.

<!-- drafting-reference-fix-20261026 -->
**2026-10-26 Drafting 条件引用规则：** 独立变量可按自身答案处理原文；真实派生取值环须拒绝，编辑目标取值关系不混为答案依赖。来源核对事项不能因改标题／role／manual而成为条件值。合并、拆分和重新识别保留来源、旧人工定义与完整新候选，转换后重新检查引用。固定变量优先是人工对齐方向；当前仍是来源识别动态图谱后提供名称／类型兼容建议，未自动继承固定业务图谱，也未迁移 Sean 历史203变量。修复、实际检查、部署与未验范围见[条件引用修复记录](testing/drafting-condition-reference-fix-20261025.md)。

**Current competition-package roles (2026-10-25 18:15 Asia/Shanghai):** 2b supplies the Vetting input originals and review scope. The 2d Appendix I checklist defines what to check and may guide Vetting as review instructions; it is not a project source, retrieval corpus or citation. The 2d Comments report is an offline example of the structured deliverable, not a source of findings to feed the model. 2e is the offline Advisory Q&A answer key and must not enter the question's model context. Do not upload or index 2d or 2e as project evidence. Frontend workflow and offline answer/report comparison require separate evidence.

**Current priority (2026-10-25 approximately 10:15 Asia/Shanghai):** Finish OER workload reduction and prove the complete-file, frontend-only workflow and elapsed time before further parser-quality work. Keep the existing six-edition SL availability baseline, but defer v4 text-order, cross-page and table improvements until the OER path runs through. Runtime09 restored readable Vetting details for the complete PRE/SCC/SCT originals, yet the task reached 0/3 documents and English PDF export failed. Its sealed ledger shows 49/49 review usage preflights and the first export preflight ended `DISPATCH_UNKNOWN` with no token observation; this is a systemic preflight transport failure, not an observed input-budget verdict. Preserve the failed export and repair the first proven blocker. See the current goal and progress ledger for the exact candidate boundary.

**Current 2026-10-26 08:00 progress goal (2026-10-25 approximately 07:53 Asia/Shanghai):** The fresh runtime06 complete PRE/SCC/SCT browser review failed at 07:49:48 from Java heap exhaustion while Hibernate materialized a source CLOB. The visible 5187 page shows Failed, 1/6, 0/3 documents reached and no exportable report. Preserve this failure, repair the load path, and repeat the complete-file workflow through the frontend. The six-edition SL retrieval baseline remains separate. See the current goal and progress ledger below.

**Previous 2026-10-26 08:00 progress goal (2026-10-25 approximately 06:52 Asia/Shanghai):** The six pinned official SL editions completed the browser-started full technical build: 19,040/19,040 pages, 56,599 clause parents and 64,650 persisted vector windows, with zero reported build failures. Bounded visible Vetting and Advisory checks saved and retrieved every edition; all twelve requested exact bodies ranked first. These results do not prove all-clause or source-quality accuracy. The fresh isolated V28/H2 candidate on 18186 contains the three complete 2b PRE/SCC/SCT originals. Its first visible-browser full review finished complete-source OER preparation and read 11,939/11,939 origins, then **FAILED at 1/3** before model planning because the project had no saved SL edition. A provisional SL2022 Batch 2 revision 1 selection persisted after reload; a second visible-browser full review started at approximately 06:46 and remains running, reusing saved observations. Neither run has a report or complete review-speed acceptance. The earlier 31-minute run remains interrupted separately. The competition SL is excluded from new input as instructed, although it differs substantively from the website revision on pages 3556-3557; equivalence is not established. Protected production services and stopped OCR remain unchanged. See the [current goal](specs/oer-sl-goal-20261026-0800.md) and [progress ledger](testing/oer-sl-product-progress-20261025.md).

**Previous official-SL and project-review checkpoint (2026-10-25 approximately 05:26 Asia/Shanghai):** The complete, browser-started v3 build of the six pinned official SL editions read **19,040/19,040** technical pages, prepared **56,599** clause parents and persisted **64,650** vector windows. All six editions are indexed and retrieval ready, with zero reported build failures; frozen manifest SHA-256 is 1ad49a68603a220637bae1a4ef027d1f1e60d046b3b81f9ffc4e0c677e90cd3. Through visible in-app browser controls, Vetting and Advisory each saved and searched every edition: the requested COM7.D010.9 body (2022 editions) or COM7.D010.10 body (2026) ranked first on edition-bound original pages **1180, 1243, 1266, 1301, 1320 and 1325**. An SL2026 old-suffix search did not return an old-edition body, and the saved SL2026 choice survived a page reload. One Advisory answer consistently identified that the cited clause did not expressly name a responsible party and opened its SL2022 Original page **1180** citation. This is bounded retrieval and answer evidence, not all-clause, reading-order, cross-page or table-quality acceptance. The complete project PRE/SCC/SCT originals are present in the isolated Vetting project, and its PRE saved reader opens; a new complete three-file review has **not** reached a result. Preserve the earlier ui05 failure and runtime04 interruption. Protected production services and stopped OCR remain unchanged. See the [current goal](specs/oer-sl-goal-20261026-0800.md) and [progress ledger](testing/oer-sl-product-progress-20261025.md).

**Historical runtime04 stall and retry boundary (2026-10-25 approximately 04:16 Asia/Shanghai):** The browser-started complete PRE/SCC/SCT review stalled at **0/19** under repeated near-full **16 GiB** heap collections. Visible Refresh timed out. Owned PID **40668** was stopped at approximately **04:16 Asia/Shanghai** after logs and a closed database snapshot were sealed; read-only database examination retained the run as RUNNING/rules/0 of 19 with no result, so it is interrupted rather than completed. Purpose confirmation and the saved PRE reader were visibly usable before the stall, but no completed review or full source-quality result is claimed. The ui05 **03:09:13 FAILED** heap-exhaustion run and separate source-list failure remain preserved. Candidate fixes are being tested before another complete-file frontend retry. A separate pinned v3 official-SL worker is listening on loopback **18183** with empty state; ui04 on 18182 remains available for rollback. Protected production services and stopped OCR remain unchanged. See the [current goal](specs/oer-sl-goal-20261026-0800.md) and [progress ledger](testing/oer-sl-product-progress-20261025.md).

**Historical ui05 reader and Vetting checkpoint (2026-10-25 approximately 03:00 Asia/Shanghai):** Visible **Refresh file status** changed the PRE business-content digest prefix from c0e4a9 to b3ade777 while the original and routing digests remained stable. The saved reader then displayed PRE parts **1/23**, **12/23** and **23/23** again. The sampled part-12 calibration table retained legible row text and column labels. The earlier unavailable/source-changed reader failure remained a real stale-pin UI defect; the refresh was recovery evidence only. The three-source Vetting page still displayed **Running, 0/19** at this checkpoint. The subsequent **03:09:13 FAILED** result supersedes that display; no completed review or complete source-quality acceptance is claimed.

**Historical ui05 project-file checkpoint (2026-10-25 approximately 02:57 Asia/Shanghai):** The isolated V28/ui05 candidate accepted the complete **7,967,566-byte** 2b project PRE upload through visible frontend controls. In fresh project proj_mvmqxfxvzrrl, PRE source **1** was **PARTIAL**, with **10,930** positions and **36** structure warnings; its saved reader displayed part **12**, and **Tender provisions** purpose persisted after reload. SCC source **2** was **Parsed** with **800** positions; SCT source **3** was **PARTIAL** with **456** positions and **11** warnings; both also showed **Tender provisions** after reload. An actual three-source Vetting run was launched through the frontend at approximately **02:55** and showed **Running, 0/19** at **02:56**. After launch, PRE saved-reader parts **1** and **12** became unavailable/source-changed while the original-download link remained; business errors were logged at **02:56:45.706** and **02:57:07.017**. The terminal result was unknown at this historical checkpoint; the subsequent **03:09:13 FAILED** state is recorded above. A ui05 Advice retry removed the prior internal draft-text leak and still cited SL2022 Original page **1180**, but contradicted its own citation about whether the responsible party was explicitly named; answer-quality acceptance remains failed. The ui04 six-edition full-original build and two-view retrieval checks below remain the official-SL availability baseline. These isolated observations do not establish complete PRE parsing, Vetting review completion, source-order, clause, table, cross-page or full business quality. The [current goal](specs/oer-sl-goal-20261026-0800.md) and [progress ledger](testing/oer-sl-product-progress-20261025.md) carry the receipts and remaining work; the 2026-10-26 08:00 progress checkpoint remains active. Protected production services and stopped OCR are unchanged.

**Historical ui04 checkpoint (2026-10-25 02:18 Asia/Shanghai):** A browser-started ui04 full-original build completed all **19,040/19,040** technical pages across the six pinned official editions, prepared **56,599** reference parents and persisted **64,640** vector windows with zero build failures. All six editions show indexed and retrieval ready. Frozen manifest SHA-256 is `a9c216099bf6f5fc09874f92e97e0cc1d053eb06579c95ac1fcc7b968c23f862`. The owned ui04 candidate was observed listening on loopback as Java PID **40716** / **18186**, Python PID **43272** / **18182** and frontend PID **25200** / **5187**. The earlier ui03 candidate-stop statement below is historical. ui04 Vetting searches were rechecked through visible frontend controls for all six editions; Advisory rechecks were in progress at this checkpoint. The failed full project PRE attempt, its DB snapshot and trace remain retained; a complete-file frontend retry on the repaired candidate is pending. These counts establish availability, not complete text-order, clause, table, cross-page or project-document quality. The 2026-10-26 08:00 progress checkpoint remains active. No formal service restart occurred; protected production services and stopped OCR are unchanged. See the [progress and failure ledger](testing/oer-sl-product-progress-20261025.md).

**Historical ui03 continuation checkpoint (earlier 2026-10-25):** Continue the approved OER/official-SL delivery in [this goal](specs/oer-sl-goal-20261026-0800.md). The fresh exact-clause ui03 full-file successor and six-edition reference-library browser checks in both Vetting and Advisory views are complete. One actual Advice chat answer passed a source-citation check. A complete project PRE attempt then exposed saved-reader and H2 persistence failures, and the owned candidate was stopped. Preserve that failed state, repair the proven blockers and repeat affected work through visible frontend controls. Keep complete-file speed evidence, source-quality gaps and unknowns. This is a progress checkpoint, not an automatic completion claim.

**Historical ui03 OER/SL progress (earlier 2026-10-25):** The browser-started exact-clause ui03 successor freshly read all 19,040 technical pages and published 57,611 reference parents and 65,551 persisted vector windows; all six official editions showed indexed and retrieval ready. Its manifest SHA-256 is `37433f8eaa181edbee070813cd9d6ec5caf5a6952ba97a55eda86f35fe4fb22a`; the isolated exact20 Java package SHA-256 is `e0fc26b3dc942f97cde87ea5a4b9cd3c3f0c2187a04499b111588b7caf0adaeb`. Visible reference-library controls saved and queried all six editions in both Advisory and Vetting: all 12 positive exact bodies ranked first on version-bound pages. An actual Advice chat for SL2022 Original `COM7.D010.9` completed in 42.098 seconds, cited original page 1180 with a visible highlight, and persisted after reload. A full 7,967,566-byte project PRE was then uploaded through the browser in a new 2b project. It showed PARTIAL with 10,930 positions, unknown page count, 36 structure warnings and unknown purpose; the unpaginated saved-text reader exceeded its 65,536-character limit. Purpose confirmation failed with an H2 MVStore `WriteBuffer` capacity error at 01:16:49 Asia/Shanghai. The owned exact20 Java candidate was stopped and a same-SHA DB snapshot retained; it has not been restored. Reader and compaction repairs are in progress. These results do not establish a Vetting review run, complete PRE parsing or source-quality acceptance. See the [current progress and failure ledger](testing/oer-sl-product-progress-20261025.md). Source publication and formal deployment remain open; protected production services and stopped OCR are unchanged.

**2026-10-24 approved execution goal — checkpoint 2026-10-25 08:00 Asia/Shanghai:** First reduce shared OER workload; then process the complete technical scope of all official website SL sources and verify built-in version display, selection and actual retrieval scope in both Vetting and Advisory through the in-app browser. Use complete files for speed and end-to-end checks. Exclude the competition/2b SL from new inputs at the user's instruction; preserve originals/history and do not relabel source identities. The six currently downloaded official sources contain 19,040 technical pages. Project-contract and SL quality optimization follow only after all SL frontend workflows are verified. Implementation is approved; the prior plan-first stop below is historical. See the [historical 2026-10-25 goal](specs/oer-sl-goal-20261025-0800.md) and [current continuation goal](specs/oer-sl-goal-20261026-0800.md).

**2026-10-24 latest instruction — plan first; broader implementation awaits approval:** The reading-first standard applies to all Vetting and Advisory inputs. Prioritize a usable frontend workflow and measured speed, then text reading order and chapter/clause structure, then complex layout and table quality. Use every downloaded official SL source plus the distinct competition original, and real project documents from `2b_Tender documents`; preserve existing exclusions and source/version identity. Reuse available native text and mark gaps rather than blocking independent paragraphs on optional quality work. New library implementation and bulk/model/index jobs are stopped pending approval of the [common OER improvement plan](specs/oer-reading-first-delivery-plan-20261024.md). The bounded current 2b browser probe and its limits are recorded in that proposal; this is not whole-package acceptance. Earlier status entries below retain their historical context.

**2026-10-24 SL priority: all seven technical versions through parsing, clause indexing and retrieval:** The current work must establish a usable chain for each exact source/version: full technical-scope parsing, chapter/clause units, vector-database indexing and version-bound retrieval. Available text may proceed with explicit PARTIAL, OCR, table and continuity gaps; quality improvement continues against that availability baseline. Preserve source SHA/version and physical-page bindings, exclude SL PRE and drawings, and retain failures and unknowns. Compact ordinary reading and the saved source/PDF/table readers are implemented; the frontend checkpoint is 46 controls, type checking and an owned build. Backend, real-source, browser, indexing and retrieval results remain separately evidenced; no seven-version availability or quality pass is declared yet. Formal services were not restarted and protected OCR remains stopped. See [SL reading and clause work](testing/sl-text-clause-improvement-20261024.md) for exact evidence, retained failures and open gates.

**2026-10-24 English generated-file delivery verified on the isolated candidate:** Automatic English translation and explicit source-translation labels preserve original downloads, saved native revisions and original-language human records. Final browser acceptance obtained nine primary files plus two cross-locale controls, verified original-byte downloads and inspected the 24-page English Vetting PDF. Final Java: 96 cases, 95 pass and one external-original skip; prior failures and pagination limits remain recorded. Formal services were not restarted and OCR remains stopped. See [English generated-file delivery](testing/english-generated-files-20261024.md) for exact evidence, test windows and delivery limits.

**2026-10-24 Java 原 27 项修复及隔离网页流程验收：** 原 26 failure＋1 error 对应测试已清理，原五 suite 65/65；最终新增来源／citation 修复定向 152/152，前端 122/122 与构建通过。内嵌浏览器仅用可见网页控件完成两份自编互斥付款材料上传、1 条跨文件发现、原件下载、人工保存／分派／刷新及 Word／PDF／JSON 下载；PDF 25 页逐页可读性已核。旧失败、空结果、预算 unknown、身份未采用和另 19 项宽跑既有残余继续保留。候选仅在 owned 18186／5187 运行，正式后端未重启、OCR 仍停；非真实 2b／七版 SL／来源质量／生产验收。完整分母与证据见[Java 与网页验收记录](testing/java-baseline-27-and-ui-acceptance-20261024.md)，源码发布不等于部署。

**2026-10-24 第二轮审计 R01–R07 源码修复（未部署）：** 语义成员／组字典 v2、OCR 同期限任务与单次派发、Paddle 临时输入释放、项目精确 SL 选版、可移植 5／6 签名及旧索引 adapter、显式 generation 重建已落代码。旧 v1／冻结记录与严格来源门保持，失败／blocked／unknown 不提升为完整；V27 未安装，私有运行 pin／产品服务／停止的 OCR 保持。实际回归、基线失败和部署准入见[修复验证](testing/oer-dataflow-and-sl-freeze-repair-20261024.md)。以下运行记录按各自历史阶段读取。

**2026-10-23 review102联合部署已完成：** 产品源码`3b014db`的联合包已上线，后端47460／18086，公共Vetting／Advisory读取服务8874／8875已更新并确认`prepare + semantic_units`；V26六字段／两触发器已安装，旧101来源／27binding摘要保持NULL，无全表回填。原Vetting已因JSON校验失败终止18／20，未重跑；部署前全局活动保护0。21业务表／2848行所选内容前后摘要相同，H2与前端原进程保持、页面未刷新、OCR仍停，无新模型／识别／采用／生成。只授启动、只读HTTP与业务保全通过，真实PRE吞吐和语义结果未验；[部署及准确边界](testing/vetting-semantic-demand-hotfix-20261023.md)保留失败与原始收据。下方待部署说明按各自历史阶段读取。

<!-- drafting-variable-alignment-current-20261023 -->
**2026-10-23 Drafting 变量基准对齐与人工新增：** 用户已批准实施，并确认 `foundationIncluded` 表示“是否包含基础工程”，不另设 combined Boolean。固定目录作版本化参考，新 LLM 变量须人工确认对应／新增，歧义保留待核；支持基准缺项补入／不适用理由、独立人工变量及主要变量选择入口搜索。定义确认、变量值采用和原文修改继续分离，历史图谱与项目值不自动迁移。定向后端 133 通过／1 既有条件跳过，前端与实际隔离 HTTP／浏览器流程已验证；正式后端仍为 review101，当前活动审查保持，由“修复并验证三模块端到端流程”统一评估联合部署。没有新模型／OCR、Sean 图谱保存或采用。具体实现、测试、失败与部署边界见[变量对齐实施交接](HANDOFF-drafting-variable-catalog-alignment-20261023.md)末节。

**2026-10-23 Vetting语义读取候选实现（round380，未部署）：** 生产caller已接`loadSemantic → scan → rules → review → evidence`；目录先筛选、选定来源写边界摘要、公共语义manifest、包内短引用、候选后取定位及相同预检复用已落代码。来源真实H2／触发器35项通过，Python读取59通过／1环境跳过；Java广回归及后续补测按[修复记录](testing/vetting-semantic-demand-hotfix-20261023.md)保留失败，不宣称整包通过。首次冷准备、原件／CAS核验与旧报告冷路径仍有成本；未纠正线上PRE、未重启服务／恢复OCR／新发模型。用户已停止本任务的Drafting实现，交其它agent处理；本任务保留其改动，仅收口Vetting。

**2026-10-23 Vetting按需审查设计再审（round378—379，代码未改）：** [公共按需spec](specs/oer-demand-driven-business-access-20261022.md)保留语义判断与按需取证方向，并补齐四处实施约束：机械校验不证明语义正确；全范围扫描与跨文件联合比较分别记执行覆盖；短引用贯通模型输出、后端定位及旧报告兼容；公共接口内部不得每次重载整图，不能只缩小响应或把开销搬到Python。相同有效预检复用仍受取消、期限及原预算约束。项目PRE在范围内，round378记录source101为PARTIAL且身份／用途unknown，身份修复与旧记录纠正分开，冻结任务不原地换源。本轮仅修订设计，产品代码、数据库及运行任务保持，未重启／派发模型；性能、来源质量与业务效果未验，详见[验收报告](testing/drafting-result-usability-20261023.md)首节。

**2026-10-23 源码整合状态（round373—374，运行服务未部署）：** Paddle完整捕获已接入固定本机CAS引用传输，六份源码／测试已合入当前工作树；正式repo的64项小fixture契约实跑通过，0失败／0跳过。完整捕获及失败状态保留，不改变Java规范化OCR输出。四份实际运行配置／pin保持旧值，OCR用户unit继续停止；真实吞吐与并发峰值未测。有界页批／模型租约复用／双引擎并发仍未实施；基于stat的资产hash复用已被可写mmap反例阻断，禁止集成。详见[验收报告](testing/drafting-result-usability-20261023.md)首节。

**2026-10-23用户已要求停止Vetting识别（round372）：** 原35件队列已停发，source100 Annex已落盘PARTIAL，保留20／47页结果、21—47页未完成。已核实并停止唯一对应OCR用户unit，18780／18771／18772无监听，协调器与两提供者均退出；H2／Java／前端保持。OCR服务保持停止，不自动重识别。Drafting多选对照及同一问题两路线已前端热更新并有限浏览器核验；资产校验复用和Paddle CAS引用传输仍为离线候选，真实并发／有界页批尚未实现或实测。详见[验收报告](testing/drafting-result-usability-20261023.md)首节；下方活动上传状态按历史读取。

**2026-10-23 Vetting详细进度已前端热更新（round366—368）：** 当前文件／方法类别／物理页及步骤已直接显示在顶部，独立内置浏览器实际source100 Annex9→10／47验证；40／40控件回归、类型及生产构建通过。只更新VettingView与测试，upload-queue字节保持，后台6292与H2／前端进程均未重启，原Drafting未保存状态保留。具体OCR引擎与GPU子阶段仍未由轻量接口报告，当前性能另按provider实际日志诊断，不能把展示修复算性能修复。详见[验收报告](testing/drafting-result-usability-20261023.md)首节；下方review101继续是当前后端版本。

**2026-10-23 NTT旁注／正文式页脚热修（review101／round354—363）：** 后端6292／18086，H2与前端保持。NTT精确来源的174处空段压缩误伤原生排版间距，已只移除该组压缩并保留分页及其它来源规则；7／7回归通过。实际线上11页、178段正文完整且178坐标一致；独立浏览器沉浸式第2页确认旁注与(e)相邻、页码和日期回到底部。旁注仍低16.05pt、正文式页脚仍非各页同高，未授Word整版完全一致。SCT全恢复313处会27→31页且多四空白页，方案拒绝、生产SCT未改，针对性修复仍待办；无新识别／模型／保存／采用。详见[验收报告](testing/drafting-result-usability-20261023.md)首节及[原件核对spec](specs/drafting-human-review-integration-20261017.md)末节；下方review100等为历史。

**2026-10-23 读取与上传队列热修（review100／round345—353）：** 后端7460／18086，H2及前端保持。Drafting初始重复整轮读取、旧任务图下载、目录大字段和同次PDF配方重复核查已定向修；实际目录705ms、完整读取22.137s（旧110.107s），8GET／11.7MB（旧18GET／30.1MB），22s剩余延迟仍未收口。Vetting新队列跨模块继续绑定原项目，硬刷新丢失File引用仍不重传；旧3／35不能凭日志恢复。后台54通过／1条件skip，Vetting前端38通过，Drafting控件及构建通过，无新识别／模型。详见[验收报告](testing/drafting-result-usability-20261023.md)首节；下方review99为历史。

**2026-10-23 Vetting进度热修（review99／round335—344）：** 后端35112／18086，H2及前端保持。逐文件轻量进度、刷新恢复、公共解析逐页／表格批次阶段及1520px源集弹窗已部署；后端30／前端36通过，真实浏览器两次刷新8份来源保持。source89已明确标为重启中断，原件SHA与47页保留，无自动重试或新模型；旧35文件队列仅8份已接收，未补造历史进度。真实长文件逐页推进及普通DOCX双视觉接线仍未验／未完成，见[验收报告](testing/drafting-result-usability-20261023.md)首节。下方review98为历史。

**2026-10-23 公共PDF渲染热修（review98／round316—334）：** LibreOffice复用受限英文hint兼容处理，原件／保存DOCX保持；原件预览接回既有SHA注册分页。在线NTT11／SCT27／SCC83页及1744正文坐标已核验，NTT／SCT全文回读通过，SCC整版未授通过。Vetting上传source89被本次重启中断，部署活动保护漏查已明确记录；后继修逐页阶段及刷新恢复，勿重发35整包。OER Word打印PDF必须共用该渲染，但普通上传视觉链未完成。见[验收报告](testing/drafting-result-usability-20261023.md)首节；下方review96为历史。

**2026-10-23 原件定位热修现行状态（review96／round299—315）：** 后端29596／18086／64GiB；H2及前端保持。原件核对复用共享Word非打印书签→LibreOffice PDF坐标，实际NTT／SCT／SCC共1,744个非空正文段落的页坐标及预览身份已核验；Sean前端第3页与多处切换已实测，未保存调整保留，0新识别／模型／保存／采用。后端19项通过；前端12文件通过、3文件与冻结基线同处失败，构建通过。此结果不代表指导范围语义、重复变量、所有来源或最终成品验收通过。详见[结果验收报告](testing/drafting-result-usability-20261023.md)首节；下方review94等为历史。

**2026-10-23 当前运行（review94／round264—276）：** 后端18420／18086／64GiB，H2与前端保持；当前草稿第三步与带标记部分出稿已部署。Sean真实前端一次生成三份，NTT实际下载且22,241正文字符保持；仍未完成三份PDF、逐页目录及新增说明页修改映射验收。图谱／106候选保持，0采用，无新识别／模型调用。详见[结果验收报告](testing/drafting-result-usability-20261023.md)，下方为历史。

**2026-10-23 当前运行（review93／round237—241）：** 业务后端35168／18086／64GiB，数据库32040与前端24568保持。仅更新Skills默认说明资源，两个恢复默认按钮真实复验；Sean图谱、106候选及模板／资料／文稿逐值保持，草稿7e8bd05a仍未确认。第三步106／106、可见错误0；无新识别／模型／采用／正式生成。详见[验收报告](testing/drafting-result-usability-20261023.md)，下方为历史。

**2026-10-23 当前结果（round218—221）：** 六处拆除标段通过真实选词和保存绑定准确Word位置，草稿65deb350；全部check／拟议fill，尚不执行。其它511节点／106完整候选保持，203业务＋167核对、待归属0。完整图谱离线计划23动作／192未决，六目标全部pending；第三步刷新后准确区分位置已绑定与修改待核对。答案格式及互斥执行仍未收口，无新识别／模型／确认／采用／正式生成；见[验收报告](testing/drafting-result-usability-20261023.md)，下方为历史。

**2026-10-23 当前结果（round215）：** 两处原文明指同一SCC8.303采用状态，前端合并并明确条款名称；草稿d6aedecf为203业务＋167核对＝370未确认，512历史节点／106候选保持，待归属0。其余510节点及已有填空条件逐值不变。固定目录已有互斥规则，但动态图谱执行接线尚缺，不能算互斥已实现；详见[验收报告](testing/drafting-result-usability-20261023.md)。无新识别／模型／确认／采用／生成，review92保持，下方为历史。

**2026-10-23 当前结果（round214）：** 未完成填空保存误删答案引用已修；前端补SCC8.303采用条件并保存为738e0d60，第三步同版即时显示。其余511节点／106完整候选保持，204业务＋167核对、待归属0，未确认或采用。六处编辑位置／答案格式／8.302互斥仍待收口；无新识别／模型／生成，review92保持。详见[验收报告](testing/drafting-result-usability-20261023.md)，下方按历史读取。

**2026-10-23 当前结果（round205）：** 同源拆除标段问题合并并将两条旧候选明确归属，草稿19cd8fe5为204业务＋167核对＝371未确认，512历史节点／106候选保持，待归属0；其余510节点及保留修改目标逐值未变。六处原文已核，原生编辑跨度及适用条件仍待连通，未授修改方案通过。无新识别／模型调用／确认／采用／生成，review92保持。详见[验收报告](testing/drafting-result-usability-20261023.md)，下方为历史。

**2026-10-23 当前结果（round193）：** 七对同源业务问题经前端合并并保存，草稿ba2f461a为205业务＋167核对＝372未确认，512历史节点及4未决规则保持。其它499节点逐值未变；106候选证据和值保持，拆除标段旧候选明确归属但未采用，待归属0。review92保持，未识别／调用模型／确认／生成。详见[验收报告](testing/drafting-result-usability-20261023.md)，下方为历史。

**2026-10-23 现行更新（review92／round189）：** 指导说明原生空段0–0观察误拒已修并部署，后端32332／18086／64GiB，H2及前端保持。真实三模板297指导锚点只读通过；新草稿ba5ebb38仅更新98节点的99处来源观察绑定，512历史节点、212业务＋167核对、106完整候选保持，未确认或采用。真实前端刷新后第三步106／106、待归属0、可见错误0；七组合并仍未执行，最终文件未验。见[结果验收报告](testing/drafting-result-usability-20261023.md)，下方按历史读取。

**2026-10-23 现行结果更新（round185）：** 同源价格波动条款引用、NSC及预制立面三对同义问题经前端合并；NSC未决与既有预制立面条件／目标保持，两旧候选明确归属但未采用。草稿755a6b9b保留512历史节点，212业务＋167核对＝379未确认，4规则仍需重绑；106候选证据和值保留、待归属0、真实第三步无错误。候选搜索、直达模板问题／范围及沟通原件PDF查看已有局部前端证据，最终文件未验。无重新识别／模型调用／模板确认／事实采用；详见[结果验收报告](testing/drafting-result-usability-20261023.md)，下方状态按历史读取。

**2026-10-23 最新部署review90：SCT6(2)准确选区跨原生tab误拦已修复。** 后端PID36484／18086／64GiB，H2、OER及前端保持；49项回归通过、1既有条件跳过，静态页脚另有基线失败保留。真实前端保存修订aca42c70，三段目标由unsafe变bound，227业务＋167核对＝394未确认，12个规则仍需重绑。512历史节点、106候选对象保持；前端仅条件编辑误改字段定义已修；原定义恢复后待归属0，真实前端再次仅改条件说明仍保持106候选／待归属0，未确认图谱或采用项目答案。真实原件离线编辑及局部PDF检查有证据，但未完成Sean正式生成。详见[结果验收报告](testing/drafting-result-usability-20261023.md)，下方旧状态按各自时间读取。

**2026-10-23 02:05 当前运行更新：review89／PID3812／18086／64GiB。** 已部署候选定义变化后的保留与逐条校正隔离；当前Sean修订252业务问题＋157来源核对，106候选保持，尚未确认或采用。前后状态核对保持、H2／OER／前端进程未重启。清单列映射已实现控件回归，实际合并保存尚待验收；详见[结果可用性报告](testing/drafting-result-usability-20261023.md)。下方review88及未部署说明按历史读取。

**2026-10-23 当前：review88已部署（候选复用同版目录和结构化展示），正在修复Sean既有结果的人类可用性。** 无新识别／模型调用；98条已完成来源占位保留历史并退出有效列表，一对严格重复及两对来源定义相同的同义问题经前端合并保存。当前254业务问题、157来源核对项、106候选保持；未确认图谱或采用事实。后端18086／PID33508／64GiB，H2与OER保持。现行要求及未验收边界见[结果可用性报告](testing/drafting-result-usability-20261023.md)和[spec](specs/drafting-human-review-integration-20261017.md)。下方旧部署／暂停状态按历史读取，当前Goal active。

**2026-10-22 后端 hotfix86 已联合部署：** 用户要求停止 Sean 原任务、修候选提取重复传输并合入 Vetting 接缝。原任务现 CANCELLED，图谱保持，5 失败／1 停止时结果未知已如实回填且不重发。提取不再发送完整字段锚点，完整语义定义有界分批；132 项为 131 通过／1 既有条件 skip。18086／PID24292／64GiB，H2、OER、前端保持；三模板／15资料／三稿及真实2b35件返回逐项保持。APB／APU新路由已上线，旧pending未迁移；Drafting本地切块／公共按需取证、DOCX视觉及整包质量仍未完成，不能宣称全部重复能力已消除。[本轮修复及准确边界](testing/drafting-extraction-payload-hotfix-20261022.md)。下方候选未部署是本次升级前历史。

**2026-10-22 Vetting准入热修候选已验证、尚未切换线上：** 公共OER路由补齐APB／APU文字清单正文标题（包含APU跨行斜杠标题），两真实原件首页经本机身份OCR准入通过；HTTP／隔离JPA／解析及源集接缝组合65项通过。未详细重解析81页、未迁移在线pending记录；原Drafting任务运行期间不重启或启动第二共库后端。DOCX视觉链及整包报告仍未验，见[接缝热修记录](testing/vetting-upload-entry-hotfix-20261022.md)。

<!-- drafting-template-route80-current:start -->
**2026-10-22用户再次明确：Drafting模板走专用OER路由。** 当前`parseTemplateUpload→DocumentParser.parseTemplate→OerTemplateEvidence.analyse`已存在并被上传调用；指导说明、修改标记、修改范围及条件在文件识别阶段产出，LLM消费已存观察做变量／原子／图谱，不重新发现结构或补猜scopeComplete。初版自动化误把完整原生元数据重复送LLM，真实NTT请求体被放大后遭守卫阻断，未部署、0模型调用；已改为复用既有观察选择及按需闭包，并部署automation80；隔离真实NTT前端一键启动／动态进度／刷新恢复已验证，原任务24/24执行后保存14条要求、18个原子节点、5条非执行关系候选，PARTIAL待人工核对，不是准确率全过。[接线及质量边界](testing/drafting-automatic-graph-20261022.md)保留失败，文件识别与变量识别分别报告。专用路由存在不等于整套准确度已验收，DOCX视觉生产链缺口仍未完成，Goal仍paused。
<!-- drafting-template-route80-current:end -->

<!-- docx-production-gap78-current:start -->
**2026-10-22手测确认的能力缺口：** [当前普通DOCX上传只做原生POI／OOXML解析](testing/docx-upload-production-gap-20261022.md)，未自动转PDF、双视觉核对或页码映射，后台没有补跑；Sean项目3模板＋15沟通资料均pageCount0／ocrUsedfalse。历史离线双视觉验证不是生产接线证据；PARSED／已上传不授完整布局质量通过。现行spec已补公共接线与分阶段状态要求，尚未实施；此前“没有重复造轮子／整体已复用”的笼统保证撤回。已上传样式已增强，第二步交互问题记录待改；没有借本次启动整批OCR，Goal保持paused。
<!-- docx-production-gap78-current:end -->

<!-- drafting-upload-write77-current:start -->
**2026-10-22 19:25手测热修：** [NTT上传保存失败已修复并部署](testing/drafting-template-upload-hotfix-20261022.md)。原因是客户端大LOB磁盘临时文件误降只读，公共H2兼容层已同时供业务后端及服务端复用，保默认1MiB阈值，不引入memFS或新栈。40项回归通过、同原件真实浏览器上传及刷新通过；后端PID38868／64GiB，数据库／OER未重启。原62来源和6草稿身份状态保持；不外推最终文稿／报告通过。Goal工具仍paused，其余架构后继与SL质量保留。
<!-- drafting-upload-write77-current:end -->

<!-- oer-demand-access-20261022-current:start -->
**2026-10-22本批公共按需接线已构建部署，转用户手测。** [现行 spec](specs/oer-demand-driven-business-access-20261022.md)保持“三模块向公共OER／RAG声明需要”的要求；本批已接 `/sources/read`、删除 sourceHits 本地闭包及 Advisory 业务扫描／查库旁路。Python40通过，Java211中210通过／1既有体积门未过，失败保留。前端5177、后端18086／64GiB和两个OER已恢复，数据库为02:56检查点的新持久化H2文件库；上午三份新保存稿及咨询52未恢复，不得沿用旧在线结论。compact frame、Drafting observation/提取迁移、retrieve复核去重仍待完成；不再扩大本批重构。[当前交接与手测限制](testing/oer-demand-access-handoff-20261022.md)为现行事实，下方未部署／未恢复是较早记录。Goal工具仍paused，SL质量与比赛包继续后置。
<!-- oer-demand-access-20261022-current:end -->

<!-- shared-capability-reuse75-current:start -->
**2026-10-22复用后继：来源和业务适配的重复整文解析／序列化、窗口父哈希、PDF存在性查询已实际修复并集成。** 业务批次160通过／1真实三原件夹具skip，公共hash57通过；窗口132及直接接缝42通过，历史PRE全部10,930单位展开复验一致。使用既有公共模块，无新栈、无跨请求来源cache；fresh原件／DB／CAS、模块权限及unknown保持。当前Goal工具paused，服务／H2未恢复、旧958MB binding未迁移、远端凭据阻断；详细已修／未修清单见[公共能力复用记录](testing/shared-capability-reuse-hotfix-20261022.md)。下方active／RUNNING与旧部署均为历史。
<!-- shared-capability-reuse75-current:end -->

<!-- source-evidence-hotfix75-current:start -->
**2026-10-22 热修现行校正：用户明确授权立即修复来源证据的重复展开及同类开销，并允许多代理。** 当前Goal工具paused，本项按后续授权执行。段落／节共享、缓冲哈希、receipt单次解析、20字段直接比较及同阶段复用已验证；Python30全过，Java组合07为256通过／1旧表示断言失败，更新该测试后08完整方法单独通过。历史PRE同输入图480,537,861→238,538,721 B（-50.3601%），全部10,930 units展开内容逐项一致；原件／正文／结构／coverage保持，18.506秒受控进程未触资源界限。不是当前封存、旧binding迁移或线上验收通过。服务／H2未恢复、旧958MB binding保留；详见[热修记录](testing/source-evidence-memory-hotfix-20261022.md)。下方active／RUNNING为历史，SL等后置，不新增栈。
<!-- source-evidence-hotfix75-current:end -->

<!-- desktop-freeze-20261022-current:start -->
**2026-10-22 12:35现场校正：Windows在11:39及12:13两次重启，原业务后端／H2内存owner／OER／前端均已退出；下方runtime37与RUNNING记录仅是重启前历史。** 用户确认两次都是桌面卡死后重启，当前先做只读归因与恢复盘点，不启动新的重负载。第一次前确有巨型来源处理，资源压力有现实嫌疑；第二次前未重启本任务服务，不能把两次均定为同一审查负载。无今日内存耗尽事件或新蓝屏转储，且缺少卡死前连续资源数据，根因未定。Goal保持active，三模块第一阶段范围不变；运行服务与H2恢复尚未完成，不把旧保存通过算作当前在线。详细证据位于`.local/desktop-freeze-20261022/ASSESSMENT.md`及`read-only-evidence01.json`。不得直接重放旧启动／审查脚本；恢复前核最新持久化状态、整机总量与串行执行边界，保留64GiB业务堆要求，不用堆上限代替实际内存预算。
<!-- desktop-freeze-20261022-current:end -->

<!-- human-acceptance-mainline-20261022:start -->
**2026-10-22现行Goal保持active：[先完成可供人验收的三模块全流程](testing/human-acceptance-mainline-goal-20261022.md)。** 旧后继f6e305b8于10:44因准备后派生图与先前冻结快照不符FAILED／0/19，未进入内容审查。最小修复复用CanonicalEvidenceService及NormalObservedPreparationService，在冻结前准备未登记来源；已有reviewed／normal登记与严格来源校验保持。clean回归84项全过（green06），旧green05的83通过／1夹具ERROR保留；测试夹具已等待原worker退出再重置mock。runtime37／18086／PID51296／64GiB已部署，35件、80取值、三保存修订及咨询索引升级前后精确相同。11:13:41从前端仅激活一次，11:14:47取得新任务022d925f-4a5d-4291-879c-1a88ed2c4a14，11:15回读QUEUED；来源快照433f610a…，27B配置8fcc18b3…保持。只接回此句柄，不重发。 PRE已沿生产边界保存并完整读回；当前NTT11页／SCT25页保存稿浏览器PDF及咨询52历史／原件高亮已有实测。真实整套报告仍待产出。当前只修流程阻断；来源管线全面收拢、SL全22,214页与质量通过后的比赛包后置，见[验收入口](testing/human-acceptance-delivery-20261022.md)。
<!-- human-acceptance-mainline-20261022:end -->

<!-- shared-source-pipeline-20261022:start -->
**2026-10-22用户重申：相同能力必须复用，上传后统一准备来源及索引，不为业务模块重复造轮子。** 实际主链是公共DocumentParser解析并保存正文／blocks／coverage及结构候选图，随后normal-observed封存完整来源单元／父chunks，index-canonical规划embedding窗口并建索引，retrieve才按query召回／rerank／回接完整来源单元。“切块到检索时才做”是错误表述。当前上传尚未自动完成封存与索引，后继触发分散于Vetting／Advisory；虽共用CanonicalEvidenceService／WindowRuntime，normal binding与indexKey仍按module区分，同key已有索引有缓存，不能直接宣称每次重复embedding。PRE原件7,967,566B／正文1,491,180 UTF16膨胀为481,512,393B候选图及957,780,050B封存，已证落点为完整outline、每part阅读上下文及manifest／canonical／chunks重复展开。后续在既有公共模块收拢：同来源修订／读取计划保留一份内容结构，以稳定引用关联条件、续段、定位和上下文；同窗口、模型／tokenizer、预处理及配方复用embedding。模块保留权限、范围、采用和业务状态，原件／结构／coverage／配方或模型变化须正确失效；不能删原文／关系降体积。按用户执行顺序先交付可验收流程，此项后置且必须以真实调用及三模块复用验证，不新增栈或平行脚本管线。详见[反馈待办](testing/human-acceptance-feedback-backlog-20261022.md)。
<!-- shared-source-pipeline-20261022:end -->

<!-- user-priority-20261022:start -->
**2026-10-22最新执行顺序：先完成既定人类验收全流程；新增问题先记录，之后集中修。** 当前只优先解除真实35件Vetting来源登记／完整回读时限阻断，再产出报告；分页、咨询和界面后继候选保留，不继续扩大前置范围。[当前主线与反馈待办](testing/human-acceptance-feedback-backlog-20261022.md)。APB61页原解析已终态PARTIAL；35件为17 PARSED／16 PARTIAL／2 EXCLUDED，来源质量与整套报告仍未通过。用户已授权以后自行重建丢失的任务测试空间，无需重复询问。
<!-- user-priority-20261022:end -->

<!-- runtime-integration70:start -->
**最新progress70：runtime34／64GiB已部署，当前保存取值的新三稿及六份前端下载已完成；新SCC74页逐张检查、92目录及两次正文保存恢复已实测。** [实际证据和未过项](testing/three-module-runtime-progress-20261021.md#progress70当前取值的新三稿及六份前端下载完成74页逐张核与正文保存恢复通过新27b已完整回读仍有内容残差)。244＝232适用＋12授权排除／2367点，恢复74张PNG与初稿逐字节相同；三旧分页症状恢复，35有限通过／39WARN，留白、缩进、未答变量及正式身份继续核。新27B52已真实保存／刷新／原件高亮，完整性改善但内部字段／采用含义及部分中文前提仍需修，不授质量通过。35件仍17完整／15部分／1APB原解析／2排除；SL22,214页质量先于打包，Goal active。
<!-- runtime-integration70:end -->

<!-- runtime-integration69:start -->
**最新progress69：分页与旧稿版本兼容后继正常三模板完整链PASS，SCC新78图已逐张核，三个指定症状恢复；仍未部署。** [当前证据与未过项](testing/three-module-runtime-progress-20261021.md#progress69正常三模板完整生成及新78页视觉完成三处目标已恢复当前前端专项尚未升级)。50有限通过／28WARN，不能外推当前80值前端专项或真实2b。旧measurement两个分支的保留标题XML断言仍FAIL，精确夹具核对中；新提示词仅复合软件覆盖，真实50仍漏答。APB到38双路＋39一路、来源质量未授；SL质量先于打包，Goal active。
<!-- runtime-integration69:end -->

<!-- runtime-integration68:start -->
**最新progress68：新27B同源同题已终态保存与前端原件回读，整题漏答仍FAIL；SCC源硬分页已精确RED，后继及旧稿profile兼容在验。** [本轮实际证据](testing/three-module-runtime-progress-20261021.md#progress68新27b真实复验已保存但整题漏答scc硬分页已精确复现后继与旧稿兼容继续验证)。新50为8／0／5，旧46与全部失败保留；两轮预算预检＋两轮answer均COMPLETED，未重发。代码候选未部署，不以旧测试helper失败或新计数授成品通过。H2／runtime33／APB原请求保护，Goal active；SL22,214页质量未过不打包。
<!-- runtime-integration68:end -->

<!-- runtime-integration67:start -->
**最新progress67：runtime33／64GiB已部署，当前80值专项新三稿及六份前端下载完成；SCC目录和两次正文保存实际PASS。** [证据与三处分页缺陷](testing/three-module-runtime-progress-20261021.md#progress67当前专项92目录已定版安全bill复用与两次正文保存通过75页逐张检查发现三处分页缺陷)。239登记＝227适用＋12授权排除、92目录／2349点保持；75页逐张为49有限通过／23警告／3失败，继续同一native／LO后继，不授全成品通过。Advisory归属及两system裸值边界已部署、无新模型复验；实际35报告／SL全22,214技术页仍未收口，质量未过不打比赛包。H2及APB原解析保护，Goal active。
<!-- runtime-integration67:end -->

<!-- runtime-integration66:start -->
**最新progress66：中文身份与字体别名修复已部署，三Word与三PDF下载成功；111页身份／页码文本回读通过，安全填空保持。** [实际证据及未过门](testing/three-module-runtime-progress-20261021.md#progress66中文身份与字体别名已修并部署111页身份回读通过安全填空保持目录删除边界仍失败)。新SCC仍有目录错页；精确旧稿字体误拒已解除，唯一新生成已终态但原239分页关系与删除条款接缝仍UNKNOWN，未授全成品通过。前端冷启动默认27B已实测；同题27B46为10／2／1、Flash48为3／3／7，不外推稳定性。实际35件为17完整／15部分／1APB原解析中／2图纸排除，整套报告待验；H2与64GiB运行保护，Goal active，SL22,214页质量未过不打包。
<!-- runtime-integration66:end -->

<!-- runtime-integration65:start -->
**最新progress65：新同题27B已终态保存并通过前端刷新／引用回原件；固定13项为10通过／2部分／1失败，旧44评分保留。** [来源评分与边界](testing/three-module-runtime-progress-20261021.md#progress65新27b答复已保存及核源固定13项为10通过2部分1失败填空专项成品已交付)。GS条件归属改善，但裸footer被猜为日期及两分支替代效果合并仍待修，不能授质量通过。截图Bill／Schedule专项真实前端保存／生成／下载及三引用页已核；临时身份、全74页视觉限制保留。APU58原请求仍PARSING、APB59未发，35件为17完整／14部分／1解析中／1身份待确认／2排除。Goal active，SL全量质量先于打包。
<!-- runtime-integration65:end -->

<!-- runtime-integration64:start -->
**最新progress64：normal10 SCC全78张新原图已逐页核完，47有限通过／31警告／0确认失败；五旧断页、两旧漏字均恢复。** [证据与限制](testing/three-module-runtime-progress-20261021.md#progress64normal10全78页新视觉已完成旧五处断页和两处漏字恢复保留31页警告)。与前端74页专项稿分别记录，不能继承真实2b身份或完整业务通过。19文件修复已推送exact2a7f27c并部署／HMR；APU58原解析继续，APB59未发，新27B同题会话尚待终态和固定13项评分。SL质量先于比赛包，Goal active。
<!-- runtime-integration64:end -->

<!-- runtime-integration63:start -->
**最新progress63：填空修复已部署64GiB，真实前端人工采用／保存／刷新／三模板生成及SCC Word/PDF下载通过，三引用页已亲看。** [完整状态及边界](testing/three-module-runtime-progress-20261021.md#progress63填空修复已部署并通过真实前端保存生成和下载分页组合恢复旧审查死任务已收口)。normal10完整三模板通过，原239关系／92目录／1311 CL／2500点保持，新78页全视觉在验。旧Vetting线程OOM但续租保活的根因已修；零Qwen／零发布的旧任务经一次受fence维护明确FAILED，来源及人工记录保留，旧40600已停。前端FAILED误当running已RED/GREEN修复、构建及HMR解锁；APU58唯一确认后PARSING20页，APB59尚未发。正式2b身份／整套报告／新27B／SL全量未过，SL不打包。
<!-- runtime-integration63:end -->

<!-- runtime-integration62:start -->
**最新 progress62：填空29项通过的修复已推送33737c3，三件真实2a已由前端一次接入新临时专项项目，旧包页面基线已核；新修复尚未部署。** [运行证据](testing/three-module-runtime-progress-20261021.md#progress62填空修复已推送真实前端专项接入分页新候选完整生成发现旧格式组合回退)。分页新候选正常生成被两处漏TAB的配置hash正确拒绝，最小修正及实际原件注册契约已1PASS，normal08／09已实际终态FAIL：新增分页使旧字体槽／防孤行控制被跳过，组合后继12准备中；原1311 CL／2500点预期已恢复，未授新视觉通过。运行11540/64GiB及H2／旧H57保护，SL质量先于打包。
<!-- runtime-integration62:end -->

<!-- runtime-integration61:start -->
**最新 progress61：用户指出的 Bill／Schedule 四类填空已用真实 2a 原件验证，明确取值可整组替换；缺值提示与三个专门工种冲突门已修，29 方法同窗通过，尚未部署／前端复验。** [实际证据与边界](testing/three-module-runtime-progress-20261021.md#progress61billschedule四类填空实测通过冲突输入仅保留对应待办尚未部署)。SCC 全79页实际为49有限通过／25警告／5失败，continuation10 准备中。运行11540/64GiB与受保护H2／旧H57保持；真实35整套报告及SL全量未过，不做比赛包。
<!-- runtime-integration61:end -->

<!-- runtime-integration60:start -->
**最新执行progress60：咨询实际错误总结回放已能在发布前拒绝，范围快照省未用候选图的后继获得83逻辑方法跨窗覆盖，未部署／未真实模型复验。前端52控件、主树build和真实21引用／中文日期／原件警告保全已通过。SCC09的34软件及正常三模板生成通过，138段／154关系／92目录通过；新79页视觉仍有5处关系异常待核，最终版式未过。用户指出的Bill／Schedule四组填空已核为缺值pending且提示不足，真实给值替换回归准备中。** [完整实测](testing/three-module-runtime-progress-20261021.md#progress60咨询发布与范围快照修复通过回归新生成完整段落通过全页视觉和bs填空继续收口)。新包29未部署，真实整套报告／SL全量仍未过，不做比赛包。
<!-- runtime-integration60:end -->

<!-- runtime-integration59:start -->
**最新执行progress59：a830399已推送并部署，主后端64GiB实核，旧H57/OCR原请求持续运行。前端49控件及构建通过，真实已存咨询回读与点击原件成功；最新Qwen答案仍有总结扩大条件FAIL。整套30来源准备返回5已登记／SCC失败／24未执行，未重发。SCC新增50来源关系的起点154／目录92通过，但新normal05完整段落检查发现p1648正文62→63跨页，正常生成FAIL，继续原生分页后继。** [当前实测与限制](testing/three-module-runtime-progress-20261021.md#progress59运行包已升级真实咨询回读通过整套资料准备及新增分页校验继续保留失败)。H1–H8及O1–O3范围保持，SL全量未过不打包。
<!-- runtime-integration59:end -->

<!-- runtime-integration58:start -->
**最新执行progress58：SCC完整条件分支/定义同族已补齐，normal04真实三模板生成1PASS，104关系/92目录/1902点稳定，新79页视觉在验。来源列表省未消费大图谱的单快照投影69回归PASS已采用；原件、PRE/Annex范围及所有真实sourceHash保持，真实超时尚待部署复测。SourceLock124PASS同包准备升级，保护H57原请求；整套真实报告、Advisory新答复与SL全量仍未验。** [当前证据](testing/three-module-runtime-progress-20261021.md#progress58scc完整同族实际生成通过咨询列表减负通过回归准备统一升级)。
<!-- runtime-integration58:end -->

<!-- runtime-source-use57:start -->
**最新执行progress57：实际2b全部35件已接入，17完整/13部分解析、2图纸排除，H57原解析保留、APU58/APB59待继续解析。解析占锁导致真实审查30秒超时已复现；短锁候选124回归PASS并采用，未部署，旧start接回前不重发。Drafting正常三模板保存/导出通过，SCC96关系/92目录检查通过，新79页视觉仍有条件导语59→60断页FAIL，正在补同族关系。** [当前证据与限制](testing/three-module-runtime-progress-20261021.md#progress57真实35文件已接入解析锁修复通过scc正常生成继续逐页收口)。SL全量质量未过，不做比赛包。
<!-- runtime-source-use57:end -->

<!-- runtime-source-use56:start -->
**最新执行progress56：来源许可新包已部署18085/40600，前端5175/38800已切新后端；旧18084/46416仅排空Annex56，H2 owner39876保持。旧13来源已实际刷新并核原件/解析hash不变、双模块许可；51前端续解析PARTIAL，52解析中、54待确认，余三文件未发。SCC双目标font-slot实转通过、联合37软件PASS，正常三模板已1PASS/88关系/92目录，新79页视觉仍待验。** 见[实际结果](testing/three-module-runtime-progress-20261021.md#progress56来源确认修复已部署十三来源实际迁移及保全通过)。
<!-- runtime-source-use56:end -->

**最新执行见 [progress55](testing/three-module-runtime-progress-20261021.md#progress55新-scc-全页检查完成漏字获得可验证的排版线索)：** 新SCC正常生成81关系／92目录通过，79页逐张检查仍7处阻断；漏字左对齐单变量恢复p977，但未授两段或最终版式通过。前端六文件已采用，后端新包未部署；原浏览器空间8消失后按既有授权恢复9，Annex原请求保持，余三文件未发需补交。旧13Word许可刷新／三pending确认／整套真实报告仍待验，Goal active。以下旧进展按各自时点读取。

<!-- human-acceptance-goal-20261021:start -->
**2026-10-21 用户要求重写后已实际启动新 Goal，状态 active；取消八点及固定截止约束。当前最高优先级是尽快交付人能操作、阅读和验收的前端、Drafting、Vetting、Advisory 完整流程及正式文件。** 先升级已验证修复，以实际 2b 资料跑前端和可读报告；Drafting 以 2a 起草、2b 对照成品，Vetting 以 2d 对照报告格式。OER 中阻塞这些路径的问题立即修；七版本 SL 全量质量、受控模型比较和质量通过后的完整比赛包继续保留，不阻塞第一阶段交付。固定 H1–H8 用户验收项与后续 O1–O3 见[重写后的统一目标](testing/unified-e2e-oer-goal-20261020.md)。测试数、容量夹具和历史整体百分比不代替业务验收；以下 progress 是历史时点。
<!-- human-acceptance-goal-20261021:end -->

**最新采用见 [progress54](testing/three-module-runtime-progress-20261021.md#progress54人工来源许可共同修复已采用待当前上传完成后部署)：** 人工用途确认／pending续解析的共同OER使用许可五产品已采用、122唯一软件方法跨窗有PASS覆盖，新JAR已构建未部署；旧13份Word许可刷新及真实PDF确认尚未执行，前端候选为保原队列未采用。Annex仍在原批次解析，不中断或重传。SCC81关系后继14软件PASS、正常生成仍待接回，LO缺字未修。以下progress53及更早按各自时点读取，不能把页面准入当canonical／正式报告通过。

**当前增量以 [progress53](testing/three-module-runtime-progress-20261021.md#progress53正常生成分页链通过真实-word-接入与-pdf-人工续跑缺口) 为准：** 正常2a三模板compiler/JPA保存／预览导出已实际1PASS，SCC70标题同页、92目录一致、1,733点稳定；候选未采用／部署，导语→列表分页与LO缺字仍FAIL。真实2b已有24份准入（23Word含13份人工用途确认＋GCT）、2图纸排除、2身份待确认、1解析中；PDF10原批次继续，整35文件报告未完成。20:05第二次退出后已独立恢复，当前SQL早于新增写入，升级前须新保全。以下progress52及更早为历史时点。

**最新执行增量见 [progress52](testing/three-module-runtime-progress-20261021.md#progress52scc保存稿真实动态分页通过正常生成保存仍待接回) 与 [progress51](testing/three-module-runtime-progress-20261021.md#progress51评分附件实际准入已修通保留解析限制与原件)：** SCC保存稿真实三次LO已验证70组标题同页、92目录一致、1,625点末两次稳定，正常生成／JPA保存和全页视觉仍待验，候选未采用。runtime24已部署，两已存评分附件实际自动准入，前端当前4份真实来源均可审，PARTIAL保留；路由66方法通过并推送b7b96db。2b整套／正式报告、Advisory新复验及七版SL全量质量仍未完成，SL未过不打比赛包。

<!-- unified-progress47:start -->
**2026-10-21当前：正式报告用实际2b项目资料生成／对照2d，合成容量fixture不得替代读者验收。** Vetting续页／11pt修复已采用、41回归及生成2通过，新Word42／native43全图已核，当前JAR产品源／classes／依赖核同，未部署。开发SQL22隔离恢复／fresh reopen已通过，H2与后端保持。新SCC92目录仍52FAIL、两标题孤立FAIL，继续完整清指导链及新revision保存前DOCX/PDF共同定版，异常保可用原稿／unknown。浏览器新授权测试空间6/p1，实际资料前端场景准备中。见[progress47](testing/three-module-runtime-progress-20261021.md#progress47报告修复已集成恢复通过转实际2b资料验收)，Goal active，SL比赛包后置。
<!-- unified-progress47:end -->

<!-- unified-progress46:start -->
**正式报告验收边界补充：** `LONG-UNIT-*`等自造长引文仅作内部容量／保全控制，禁止作为正式项目读者样张或以其通过证明可读性。真实应用调用自造E2E输入与实际2b比赛来源分别标明；正式读者样张采用实际2b范围内项目资料，格式参照2d报告。当前新Word42页的混字号修复已实际渲染验证、41项回归通过，仍未部署，整体赛方版式未通过；SCC新83页完整目验发现两处标题孤立。开发API／typed／SCRIPT22保全已完成，隔离恢复待执行，SL比赛包仍后置。

**2026-10-21 当前执行：最终文件格式须在真实产物中对照，最新浏览器全链及全部版式未通过。** Drafting以2a标准模板生成、参照2b项目合约身份与样式；Vetting正式五栏意见表／Checklist的赛方样例在2d，另核2b项目身份要求。新三标准产物NTT11／SCT25／SCC83已真实预览导出、三对同字节；新94页raster已完成，逐页视觉及2b对照在进行。Vetting42页与17页长引文续页已实看，字体对照发现Word动态页码11pt／标签8pt基线不一及Word/native家具字号不同，最小修复准备中，不能称格式已通过。七版各自双页真实dual全部终态，但不授全22,214技术页／真实检索通过；SL比赛包继续后置。后端formal19、H2不动、Goal active。当前完整证据与未完成项见[progress46](testing/three-module-runtime-progress-20261021.md#progress46最终文件参考对照实际三模板产物和七版双路终态)；以下progress45及更早为历史快照。
<!-- unified-progress46:end -->

<!-- unified-progress45:start -->
**2026-10-21：当前主树组合762逻辑用例已获得跨两窗完整通过覆盖，Drafting六产品及12测试／fixture和一处Advisory过时提示词断言已精确采用源码，未部署。** 原窗759PASS／3FAIL，独立补窗3PASS并在同一次编译目录完成package；原失败保留，不称单窗762全绿。SCT5孤立标题已由完整25页逐张原图核验消除，三份2a标准模板的完整预览／导出、参照2b原件的逐项版式对照、Word与浏览器最终包仍未通过。Vetting旧新原生43页续页归属已有通过证据，旧DOCX经LO的42页有四页错owner；后继仅补相邻记录表的段落边界，37回归与保存报告生成通过，新LO42页已确认owner修正但单词短尾仍FAIL，Writer未采用。SL混合公式三块字面投影的最小候选已150回归及真实raw的4capture／2combine／1dual通过，LaTeX解释和原来源FAIL／UNKNOWN保持；Python候选未采用。其余六版开始串行真实引擎验证，22,214技术页全量质量和检索仍未完成，SL未过不做比赛包。OER同unit保持运行，后端formal19及H2未重启，Goal active。证据见[progress45](testing/three-module-runtime-progress-20261021.md)和[SL质量说明](testing/sl-technical-source-and-retrieval-quality-20261021.md)。
<!-- unified-progress45:end -->

<!-- unified-progress44:start -->
**2026-10-21：前端项目身份的手工采用、拒绝替换、明确确认与刷新恢复选择已实际通过；Drafting full12 的25页仍有 SCT5 标题孤立，最终版式未通过。** Drafting 软件跨窗覆盖98个唯一方法、共103次执行，原失败保留；SL Note9 的 Java导出→Python实际CAS／冷registry→Java真实投影消费三段组件已各完成实际验证，仍未授来源准入、真实检索或七版全库质量。18780当前运行接缝需恢复，尚未执行新的真实dual。新UI项目及采用值晚于SQL20，下一后端替换前须补当前数据保全；详见[progress44](testing/three-module-runtime-progress-20261021.md#progress44当前前端身份闭环drafting完整生成和sl跨语言组件链)和[SL质量说明](testing/sl-technical-source-and-retrieval-quality-20261021.md#当前note9正常链的跨语言组件验证progress44)。SL质量未通过，不执行比赛包绑定、压缩、归档或恢复。
<!-- unified-progress44:end -->

<!-- unified-progress43:start -->
**2026-10-21：Goal 已实查恢复 active；SL Note9 当前 capture 的同分母源评分完成。** Stream 的672格／12表外成员／87关系／5完整组保持全通过，Network与pdfplumber旧失败不删；输入由当前7页和逐字节保留的历史219页组成，不授fresh226、全库、canonical发布或真实检索。Drafting联合97项实际96PASS／1FAIL，继续定位字体hint统计与保留契约，尚未采用。见 [progress43](testing/three-module-runtime-progress-20261021.md) 和 [SL质量说明](testing/sl-technical-source-and-retrieval-quality-20261021.md)。SL质量优先、比赛包后置不变。
<!-- unified-progress43:end -->

<!-- unified-progress42:start -->
**2026-10-21：SL Note9 跨页消费修复已通过 Python27 与 Java85＋补1的实际回归并精确采用六文件源码，未部署；七版 FWP 的 14 原页有界源评为 224 项中 219 PASS／5 UNKNOWN。** 不授当前运行、真实检索或全部 22,214 技术页质量通过；完整状态与失败保留见 [progress42](testing/three-module-runtime-progress-20261021.md)。先 SL 质量、后比赛包的用户顺序保持，包作业没有执行。
<!-- unified-progress42:end -->

<!-- unified-progress41:start -->
**2026-10-21 用户最新执行顺序：先解决 SL 解析、条件／跨页证据与实际检索质量，再做比赛交付包。SL 质量未过关期间，不执行或重复比赛包的绑定、压缩、归档、恢复验证，不因代码小修复重打包。** 已存原件、历史修订、失败和包均保留；已完成的 SQL20 开发保全不当作 SL 质量或比赛交付成绩。统一 Goal 保持 active，三模块修复继续，完整比赛包仍是后续交付要求。当前实际状态见 [progress41](testing/three-module-runtime-progress-20261021.md)。
<!-- unified-progress41:end -->

<!-- unified-progress40:start -->
**2026-10-21：E1实际78项通过并采用源码、未部署；Vetting小修复已提交推送。运行仍formal19，Goal active。SL七版全库来源／检索质量未通过：历史单版诊断与实际嵌入、SL四题回归的准确边界见[SL质量说明](testing/sl-technical-source-and-retrieval-quality-20261021.md)，不以包恢复、文字保全或向量数代替质量。** 当前状态与新API保全／Drafting无效分页候选证据见[progress40](testing/three-module-runtime-progress-20261021.md)。下方旧progress按当时时点读取。
<!-- unified-progress40:end -->

<!-- unified-progress39:start -->
**2026-10-21 当前状态：Vetting JSON 三行修复已通过实际39项回归并采用源码，未部署；Drafting 93项与新完整生成通过，但25页逐张复核仍有五组单行／单词续页，候选不采用。NSC／BSSSC两种安排均可选BS工种的前端未保存切换已实际验证。运行仍formal19、受保护H2保持；统一Goal active，不再用无固定验收分母的“整体80%”表述。**

当前唯一状态明细与证据索引见[progress39](testing/three-module-runtime-progress-20261021.md#progress39-的证据与具体缺口)；以下各 progress 块为历史记录。Advisory E1候选回归及D1语义、Word最终分页、Vetting业务与续页标识、全部SL技术页质量和完整DB／CAS／历史／索引比赛包继续保留未完成。
<!-- unified-progress39:end -->

<!-- unified-progress38:start -->
**2026-10-21 当前状态：formal19 已实际部署，运行已推送的 `a5f6a2995678333fc81e8f9082fc0bf69e3e2c4d`；当前主树 572 个逻辑调用用例通过。升级前后数据保全及 SQL19 隔离恢复已关闭，受保护 H2 未重启。统一 Goal active。历史“整体约80%”缺少固定业务验收分母，撤回作为当前进度的表述。**

Drafting 私有 H4 的 85 项回归及 full09 完整生成实际完成，24 页逐张实看：两张残文整页消除，四处绑定来源字形完整，但仍有 5 组标题／引导行孤立、1 组单词续行、3 组段首单行跨页，最终版式 FAIL，未采用／部署。Advisory 同题同源同 27B 真实复验完成，固定 13 项由 4/100 提升至 74/100（10 PASS／2 FAIL／1 UNKNOWN；可能上界 82 不计得分），回答从仅 limits 改善为有引用的实质规则；末段触发范围扩大及完整合同层级证据边界仍 FAIL。SSE／保存／历史／实际初始与 repair 提示词／4 次付费生成账均已核，0 重发。H5 首轮 83 pass／8 error 保留；仅修互补布局控制误去重及夹具 ContentTypes 后，同 91 方法／断言实际全部通过。full10 已生成 24 页 PDF，1 JUnit pass；原审计预期32项全应用而实际27 APPLIED／5 SKIPPED_CLEARED，原 FAIL 保留。保存文件后继已核5处与旧授权clear账一致、27控件精确逆向后全文及其他包字节保持；新24页已raster并在逐页目验，最终版式待验。SL 七版完整原件＋selected14 已存 native 修订子包已实际归档／fresh restore／七版冷校验，48 payload／约 1.54 GB 完整恢复、17 CAS 核验通过；这不授全量来源质量、完整 DB／历史修订／索引或运行迁移通过。Vetting 最终内容／赛方版式／Word、SL 全部 22,214 技术页与完整 DB／CAS／索引比赛包继续待验，不用代表页、软件测试或单题质量分代替。详细状态、证据及保留边界见[当前验收看板](testing/three-module-runtime-progress-20261021.md#progress38-的执行证据与限制)；以下 progress37 及更早块为历史时点。
<!-- unified-progress38:end -->

<!-- unified-progress37:start -->
**2026-10-21：联合595逻辑用例已获同源码跨两窗成功覆盖；SL／mixed-source的29文件已精确采用，尚未部署。SCT真页眉候选80项通过，新完整生成98.578秒／29页，三处字形完整性保持，但第4页正文仅剩“Page)”的回退仍待修，因此Drafting12文件未采用。整体工程估计仍约80%，Goal active。**

595包含参数化调用身份：主轮594pass／1error，缺执行输出目录的一项在完全相同962来源文件的补窗1pass；保留原exit1／error，不能写成单窗595全绿。SL Java126／Python mixed63实际通过，旧正确54份unit摘要保持；Root只采用SL19＋mixed Java7＋Python3（12替换／17新增），三份未知untracked保持。当前后端仍formal18，无新增模型／共享SQL／服务启停。SCT新29页已fresh raster，Root实看联系表和4处原图，4／26页短尾FAIL；独立逐页检查与原生Word未验；Advisory最新反馈修复真实复验、Vetting内容及赛方版式、全部22,214技术页和DB＋CAS＋索引比赛包均继续保留。详细证据见[本轮实际进展](testing/three-module-runtime-progress-20261021.md#progress37联合回归与独立oer修复采用)；以下progress36及更早块均为历史时点。
<!-- unified-progress37:end -->

<!-- unified-progress36:start -->
**2026-10-21：SCT候选69项回归全通过，完整三文件生成及SCT转换完成，三处掉字按来源位置及新27页逐张复核恢复；6／12页标题版式仍待修。SL Java最小后继实际116/116、0失败／错误／跳过，原111pass／1failure／4skip保留。候选未部署，整体工程估计仍约80%，Goal active。**

SCT完整生成93.406秒，16GiB堆／24GiB Job、28,721输入pins保持、自然Job0；NTT／SCC全部ZIP项保持，SCT32个hint改动可完整逆转，469绑定账保持。原观察器对P685误要求全文唯一，合法来源P642／P685分别在14／15页；保留原FAIL，后继按各自CS／CL核三目标3/3完整，未重新生成。新27页已raster并独立逐张实看，身份／页码可见，未见空正文／孤立短尾／明显重叠裁切；Root另亲看4目标页和3联系表。6／12页续文在正文标题之前的问题仍FAIL，原生Word未验。

SL Java最小后继只拆分元数据版本拒绝的既有CHUNK错误类别并补齐回放fixture根，全部116测试字节不变，实际116/116、39.906秒、3,035pins保持／自然Job0；5个实际来源正向拒绝转通过，新增结构12项亦通过。原111pass／1failure／4skip原样保留，候选尚未采用或部署。七版代表页331处分隔／换行已逐项实看上下文；另发现私有来源候选的两种行分组重用lineId，不授条件范围，正在修其首个接缝。精确像素身份及全部22,214技术页／DB＋CAS＋索引比赛包仍待验。详细证据见[本轮实际进展](testing/three-module-runtime-progress-20261021.md)；以下progress35及更早块为历史时点。
<!-- unified-progress36:end -->

<!-- unified-progress35:start -->
**2026-10-21：SCT固定5档掉字诊断已实际终态；RED精确复现3处，单独移除Latin run的eastAsia hint后3处完整恢复，原12pt与水平起点保持。尚未做新15页视觉或完整27页复验，未采用产品／部署。**

窗口70.069秒、5次串行LO转换、35输入pins保持、每档24GiB／0retry／自然Job0；只换eastAsia备用字体恢复1/3，删rightChars为0/3，改左对齐也恢复3/3但改变原排版。优先继续保留两端对齐的源绑定hint修复，不从小样文字恢复授最终版式通过。SL坐标94及已推源码、正式运行formal18、三模块业务缺口与全版本22,214技术页及DB／CAS／索引比赛包状态保持；详细证据见[本轮实际进展](testing/three-module-runtime-progress-20261021.md)。统一Goal active，完整范围不变。
<!-- unified-progress35:end -->

<!-- unified-progress34:start -->
**2026-10-21：SL DPI／整数画布接缝实际94/94通过，2产品＋1测试已精确采用源码、未部署；SCT完整生成27页无空正文／旧短尾，但3处缺字与续页body标题位置仍FAIL。统一Goal active。**

94为81旧＋13新唯一方法，0failure/error/skip，43.812秒、24GiB、单child／0retry、输入保持／自然Job0。真实保存字节覆盖7来源／14页，布局观测明确为authored数值控制，不授真实dual、来源质量、affine或canonical采用。SCT一次完整生成91.921秒，原26,784 pins保持；新27页全部raster并逐张独立目验，身份／连续页码保持，原生内容与465CS＋4既有删除、313spacing／22边界核同。SCT候选仍私有，最终版式未通过。

运行服务仍formal18，本轮0新模型／0共享SQL／0服务启停。SL全部22,214技术页与完整DB／CAS／索引比赛包、Java SL消费／多版policy接线、Advisory实答、Vetting内容及最终Word／浏览器验收继续保留；证据和当前剩余项见[本轮实际进展](testing/three-module-runtime-progress-20261021.md)。
<!-- unified-progress34:end -->

<!-- unified-progress33:start -->
**2026-10-21：SL统一179实际178pass／唯一Win1314环境skip，原完整8通过；11份Python源码／测试已精确采用主树。七真实版本native导入与冷校验7/7、十四原页raster14/14均完成，来源质量继续待验。Goal active、完整范围不变。**

本轮178pass／0failure/error／1skip，73.422秒、24GiB、pins同／自然Job0；不追认179全绿或符号链接保护。代码采用4产品／7测试文件，保原scope／身份／重建／退出fresh hash门，完整8不重跑。普通发现未启用actual fixture时明确skip、显式无效fixture继续失败的最小测试门已5项文件级自检通过；全部8方法／helper未变。已推送Advisory检查点`b21ac5e…`的65项修复反馈不授新模型质量，当前运行服务仍formal18。

七真实来源已实际导入原件/raw/observer源码并fresh冷校验，85.938秒、17CAS文件／921,888,326bytes。14张原PDF物理页分别两串行窗口全部渲染、Root已逐张看，37,093 glyph含目标外20,793全保。真实页发现ceil整数canvas与144dpi内容extent不能混同，部分版本可见词间隔没有space glyph；v2 reference/affine/reading order、同源dual与adoption仍待补，不从首看或去空白相等授质量。全部22214技术页、DB／CAS／索引离线包未完成。

SCT资源最小后继实际完整生成93.469秒成功；两旧短尾合并，但新PDF28页中第7页确为空正文，最终版式仍FAIL。保留旧观察器断言和失败票，先系统核剩余22派生边界与原硬分页关系，不逐页试删或按页数放行。详细证据见[本轮进展](testing/three-module-runtime-progress-20261021.md)。
<!-- unified-progress33:end -->

<!-- unified-progress32:start -->
**2026-10-21：formal18已实际升级并保全数据；新27B实答仅资料界限，业务FAIL。Advisory精确修复反馈3文件已通过65项回归并采用源码，尚未升级运行。SCT61及六原件结构、SL同源完整8均通过，最终质量仍待收口；整体约80%为工程估计，Goal active。**

已提交推送`aa8b8b83b17b515a9a847e695e9010ff816f32be`。新后端运行JAR `9aa85f94…`，16GiB堆；SQL18独立恢复22表／1208行／19DOCX／9PDF，受保护H2 owner不动。升级前后85接口全部200，82body逐字节同，3份Vetting报告变化已独立核清；8份完整typed文件前后相同。新43页PDF全部查看，未见明显重叠／越界／截断；原件内容、Word布局及赛方版式一致性仍单独待验。

formal18新唯一27B会话实际8HTTP／1create／1ask／0retry，2cap1预检＋2回答，保存与两次历史回读一致、历史全typed记录／prompt保持、完整effective system已核；模型analysis因无依据的正式条号被拒，最终仅limits。固定13项独审可授4/100、含UNKNOWN上界26/100，不能将拒绝内容当发布成果或由单例推断模型全面优劣。SCT RED4精确1pass／3预期断言失败，GREEN61/61；六源夹具首轮类型编译错保留，最小类型修正后6/6、202ZIP项／76载体／30产物核对通过，完整生成对照与最终逐页版式继续执行。

SL原8链窗口598.047秒仅7pass、第8未开始，保留不完整原票；调用内复用既有validation_session的新5负控全部pass，相关旧项11pass／唯一Win1314符号链接环境skip。原17不追认全绿，符号链接保护仍未验；随后另新同源原8完整链实际8/8、190.531秒、24GiB、pins同／自然Job0，旧598.047秒不完整票保留。原始响应和CAS不删，全版本22214技术页及DB／CAS／索引离线包未完成。详细证据及后继见[本轮实际进展](testing/three-module-runtime-progress-20261021.md#progress32实际部署保全与真实复验)。
<!-- unified-progress32:end -->

<!-- unified-progress31:start -->
**2026-10-21：27文件修复已按清单精确采用主树；384唯一软件通过与同源JAR文件门已收口，尚未切换运行服务。**

Root在任何写入前核全部27 oldSHA／新增不存在，全部候选与实际384源码逐字节一致；采用后核27 newSHA。主树941来源保持，唯一随后差异是去掉一个测试空行的4个尾空格，token序列不变、无产品／JAR变化。采用票`.local/e2e-20261020/main-adoption-round18-preparation01/root-adoption-actual01.json` SHA256 `bbf62c4cf358c18509a3c55dc5d9f3182d917b40c0288ef0b239b21662866d2c`；原379＋补5及失败／skip账原样保留。当前业务质量边界、SCT剩余分页、SCC92来源定位和SL全版本离线包不变；先按用户授权提交推送，再fresh保全现有API／typed／SQL与恢复，H2 owner不动后才升级。整体工程估计仍约80%，Goal active。
<!-- unified-progress31:end -->

<!-- unified-progress30:start -->
**2026-10-21：整体约80%为工程估计；统一候选384个唯一软件测试现均有实际通过记录，最新候选尚未主树采用／部署。**

原统一384轮为379pass／5skip／0failure/error，5项只因组合命令漏传sourceDir；本次同941源码仅补这5项，实际5/5、37.250秒、16GiB、pins同／自然Job0。逐身份核5skip与补5完全同集；保留原轮，不改称单轮384/384。单次离线package文件门已通过，新JAR9aa85f94…尚未部署。Vetting校验器后继实际317/317，Checklist的field roles／same object／完整scope仍unknown，不能由软件绿外推业务正确。

SCT完整生成同输入34→32页，两份共66页已分别逐张审；空正文3→1，仍4短尾。32页身份／连续页码保持，剩余问题已落实原件转排、页眉页脚占高与新增分页边界，最终版式未通过。SCC06全部92目录目标页值正确，但1097应用CS只保留1005，缺92；不能用named总数1518冒充定位恢复。34个PAGEREF缓存私有副本方案已备未执行，原件／compiled不动。

SL四页自造材料实际4POST／8fresh引擎完成，0retry；142个原始CAS文件与8份capture及生命周期已本地字节保全，导出0新HTTP／provider。内容质量／完整8链待审，不授比赛来源通过；所有版本22214技术页及完整DB／CAS／索引离线恢复未完成。Advisory新实际发布独立76/100，通用约束10项软件通过仍待部署后真实27B复验。正式17／受保护H2／前端未启停，统一Goal保持active。后继按27文件清单采用、提交推送、fresh保全后升级，再做真实模型／浏览器／版式复验。
<!-- unified-progress30:end -->

<!-- unified-progress29:start -->
**2026-10-21：本轮新增SCT完整生成对照与SCC真实显式刷新；统一Goal保持active，候选尚未主树采用。**

SCT同三原件、同合成身份、同完整qualifiedPackage流程，baseline与candidate各实际1JUnit通过、0failure/error/skip，分别106.594／104.032秒、16GiB／Job24GiB、pins同／自然Job0。实测34→32页；NTT/SCC全部ZIP部件逐字节同，SCT只有document.xml变化。Root独立精确逆转54处已清空静态页脚段落spacing后，整个XML完全相同。不是此前浏览器40页案例已修，也未授最终版式通过；两新PDF逐页raster准备中。

SCC UNO05实际43.469秒成功，1LO／1load／两次显式刷新／1export／0retry、Job24GiB、58输入pins保持、自然Job0。全部92目标精确复核：34旧错全部修正，58旧对保持，0现错／0新错／0目标位移，仍84页。但92个目录行的CS持久来源书签在刷新中消失，剩余1426的anchorText保持；新PDF命名目标0，不能授来源定位或产品安全采用。独立审查已绑定92个CS本revision的来源公式及TOC/hyperlink/PAGEREF；06拟显式typed UNO导出并只读观察精确范围，不猜测重建。84页raster已实际完成，7联系表，Root全文仅看1–3页，其他仍待逐页，不移用旧135页视觉通过。

Vetting RED10实际1正控／9指定断言失败，26.579秒；后继GREEN169实际166pass／3failure／0error/skip，56.016秒，pins同／自然Job0。3失败均为实际AiGateway在dispatch前编译新schema时拒绝anyOf/null/integer，不改原断言或缩分母。最小有界校验器候选与真实gateway正负控在准备；原执行前静态Must0不能追认实际通过，独立审查遗漏已显式纠正。Checklist相关业务仍未通过。

Root另fresh核本机OER：18780 health200，当前WSL coordinator mainPID619420 active/running，实际boot cb1919f2…及complete-e2e配置71e7a03b…精确绑定；Paddle3.6.0/MinerU4.0.10为声明bf16，尚无新推理证明。全新四页双引擎／独立8链与SL所有版本高质量成果及DB/CAS/索引离线包仍未完成。Advisory新发布独立76/100保持，通用CONTRACT10软件通过尚未部署或新模型复验。正式17/H2未启停。细节见[实际执行进展](testing/three-module-runtime-progress-20261021.md)。
<!-- unified-progress29:end -->

<!-- unified-progress28:start -->
**2026-10-21：整体约80%为工程估计。核心链路已跑通，当前重点为质量、修复集成和全版本离线包。**

Drafting SCT候选实际57/57保持；精确授权新增PAGE的夹具修正后，2a／2b六原件安装story结构复验实际6/6、0failure/error/skip、48.640秒、16GiB、pins同、自然Job0，202原ZIP项／76载体APPLIED／30产物已核。不代替完整body policy和最终PDF分页；SCT完整生成baseline/candidate两leg在准备，SCT原件29页到生成40页、SCC34/92目录错页仍未收口。

Advisory新真实27B的实际发布经21来源完整范围独立核对，13项固定分母得76/100，业务FAIL：优先规则新增前提／收窄范围及tender角色被推成实际签约或项目阶段。旧raw76与旧实际发布须分开。通用转述／条件／角色元数据约束候选实际10/10、27.000秒、pins同、自然Job0；尚未主树采用／部署／新模型语义验证。

SL隔离fixture后继实际154/154、0failure/error/skip、86.594秒、24GiB、原候选／副本／依赖pins同、自然Job0；旧0测试与148pass/6error现场保留。全新4页软件自造PDF已真实native捕获和raster，Root逐页看完；不属于比赛来源质量通过，双引擎及8完整链尚未执行。全版本22214技术页高质量成果及DB/CAS/索引离线包仍未完成。

Vetting最新91/91保持，来源binder已静态合并为RED10／GREEN169，尚未执行。SCC UNO04实际在private pipe阶段失败，load/update/export均0，owned遗留均清理退出；05环境与同次观察窗联合修正已准备、未执行。已终态58022／77793登记已清，当前无Root运行窗口；正式17和受保护H2未启停。最新远端检查点ceaa250保持，本轮新候选均未主树采用。详细证据见[本轮实际执行进展](testing/three-module-runtime-progress-20261021.md)。统一Goal保持active。
<!-- unified-progress28:end -->

<!-- unified-progress27:start -->
**2026-10-21：本轮已有新实际执行。SCT候选RED4精确2pass/2指定failure，GREEN57实际57/57；安装story六原件复验实际5pass/1fixture failure，未授六源／最终分页通过。**

同案例新真实Qwen27B已完成message38/session0fa513ad-1e13-4913-958f-c78f8f1afc86，8应用HTTP/1ask/0retry；新鲜before2/after4SELECT完整typed导出、有效提示词、保存/历史与账本核同，实际2cap1 preflight+2answers。实质analysis已发布且保留局部可用成果，但同编号优先规则被新增前提、tender元数据被推为实际签约/项目阶段，业务仍FAIL；同13项独立评分待审，不移用旧76分。

SL154已实际148pass/0failure/6coordinator fixture import errors/0skip，24GiB/naturalJob0/原候选与副本/依赖pins保持；首轮缺samples的0测试失败也保留。SCC显式UNO prepare03因portable Python launcher/worker PID不同被严格身份门拒绝，0.672秒终态、原件/复制件/pins保持，尚未导入UNO或启动LO，不能称刷新质量实测。SCT六源夹具精确授权PAGE保护、SL隔离fixture、UNO core解释器及Advisory通用语义约束后继均在私有准备，未采用主树。正式17/受保护H2未启停，已启动Root窗口全部接回终态。细节与逐项证据见[本轮实际执行进展](testing/three-module-runtime-progress-20261021.md)。统一Goal继续active，完整范围保持。
<!-- unified-progress27:end -->

<!-- user-sl-package-and-push-20261020:start -->
**2026-10-20用户最新确认：SL技术部分的比赛目标，是把所有版本的高质量解析结果及数据库完整打包带入比赛；不能只带最新版本或部分开发样本。**

各版次、原件格式与源修订保持独立身份，逐版本盘点原件SHA、解析／canonical修订、质量／unknown边界、数据库与CAS／索引恢复关系。已接受的结果与尚有PARTIAL／未完成区域分别标明，不能把有价值的局部结果丢弃或把未验结果包装成高质量通过。沿既有处理链和数据库／离线包机制补齐，图纸排除、扫描分阶段与不猜合版的既有范围保持。版本分母及具体缺口见[SL技术全部版本离线包清单](specs/sl-technical-offline-package-20261020.md)；该清单先盘点当前实际证据，未实际打包／恢复的项目不得称已可携入比赛。

用户同时明确授权“这轮完成后先提交并推送到远端”。本轮可交付修改验证、统一集成后先做一次Git checkpoint，不等待统一Goal全部完成。先核分支／远端／变更归属／必要检查及密钥排除，只提交代码、测试、文档和可版本化打包清单；原件、数据库、模型、密钥与大体积运行证据保留忽略的本地目录。先前“No commit/push”记录属于旧授权时点，不再阻止此次明确请求；仍不授权force push、reset、生产部署或中断受保护H2 owner。
<!-- user-sl-package-and-push-20261020:end -->

<!-- unified-progress26:start -->
**2026-10-21：真实浏览器已下载三Word／三PDF，NTT11／SCT40／SCC84共135页已全部逐页亲看。身份与页码连续性成立，SCT空页/短尾及SCC目录错页仍FAIL。新前端身份引导已采用主树，完整211/211、类型检查及生产构建通过，真实点击只读1plan、0generate并正确聚焦。**

Vetting全91后继实际91/91、0failure/error/skip、63.125秒、2076pin同、自然Job0，原85pass/3failure/3error及exact2诊断保持；此候选尚未主树统一采用/升级。SCT同源原件实转29页，对照生成40页，确认新增分页问题；两处末字丢失在原件PDF11与生成PDF16均复现，首损失界定为当前转换兼容，未归Editor正文损失。SCC34目录行错页，93原生字段/92书签完整且缓存沿源保持，刷新尚未实测。两原件串行转换均自然Job0、24GiB、16pin同；所有Root窗口已接回终态，正式17/H2未启停。详细证据和问题编号见[最终导出版式验收](testing/drafting-final-export-layout-20261021.md)。

SL scope repair02/154软件计划及4页新capture/8整链方案已备但未执行；所有版本完整高质量成果和DB/CAS/索引离线包仍未完成。Advisory本轮0新真实Qwen，原76/100业务FAIL不变，单次27B复验待Root新鲜before/wire/唯一发送。统一Goal继续active，完整范围不缩减；以下progress25及更早块保留历史时点。
<!-- unified-progress26:end -->

<!-- unified-progress25:start -->
**2026-10-20：formal17真实浏览器已完成Drafting人工身份采用、取消及明确替换顶部项目身份，随后成功生成新文稿；统一Goal继续active。整体约75%～80%是工程估计，不是测试通过率。**

隔离项目round03b第一次生成因两个contractTitle必填值未采用而被正确拦住，旧文稿字节保留；人工填写测试编号E2E-F17-20261020及虚构项目名后，先取消替换、再明确确认替换，顶部身份实际更新。第二次新输入生成58.651秒成功，新revision为839e3384-6bb3-4210-b829-05a1e25fca92，无alert。浏览器证据在`.local/e2e-20261020/browser-formal17/round19-state.json`与同号snapshot；本次三Word／三PDF尚未导出及逐页验收，阅读修改映射2项仍未验证。缺身份时前端提前引导的候选已实际RED1复现、修复后GREEN1通过，原焦点／保旧稿／人工采用断言保持，尚未采用主树或运行新完整前端套件。

Vetting身份与报告metadata组合实际91项：85通过、3failure、3error、0skip；原计划80遗漏了11个参数化实例，后继须保全全部91。taxonomy的coordination非法类型、Recovery fixture未注入同权威resolver已定位并准备候选；两个Report断言仍先做原Writer诊断，不能提前归为排版或放宽断言。Checklist来源／字段角色关联尚未业务通过。formal17升级后53/53完整接口HTTP200，49逐字节相同，4份Vetting差异已独立审查；本次16finding／69人工记录／32evidence全字段逐序保持，Word两类引文各16次。报告正文隐藏内部snapshot hash符合新设计；产物metadata保留同ID仍在候选验收。SQL17之后新增写入要求后继重启重新完整保全，受保护H2 owner保持。

SL七来源代表性14页typed native实际全部返回，53.36秒；各自.030五项至.040边界均保留，与各自同源研究全文去空白7/7相同。接受票`.local/sl-oer-next-bounded-window01/actual-native01/root-acceptance01.json`及`boundary-review01/boundary-review.json`；这不代表全页质量／canonical采用。新同链scope候选独审发现已知SL可删标签降ordinary的Must及缺少完整publish/hydrate/registry冷重建测试，已安排私有最小修复，候选尚未执行／采用。所有版本完整高质量成果与DB／CAS／索引离线包仍未完成，不能用14页缩小范围。Advisory本轮仍0新真实Qwen请求，上一27B业务76/100 FAIL保持；准备同case的单次27B验证。Git检查点eb9a10e已推送，以上新候选未包含其中。以下progress24及更早块保留历史时点。
<!-- unified-progress25:end -->

<!-- unified-progress24:start -->
**2026-10-20：本轮检查点已提交并推送 `codex/e2e-oer-20261020`，commit `eb9a10ecda339044bfe9a80d19066203a53d9e5f`，本地／tracking／远端精确相同。统一Goal继续active。**

SQL17新逻辑快照已实际在独立owned文件恢复，16GiB堆、38.656秒、770输入pin保持、自然Job0；22表／1196行、最新消息35/36、16份DOCX／6份PDF完整BLOB及关闭后重新打开通过。恢复接受票 `.local/runtime-preparation17/restore01/root-acceptance01.json` SHA `5b6904032562aabf526b580f3aa41de147611c11e8ffcf0d97e8b1bf8770f838`。53份before完整接口及30份上传文件字节保全后，Root只停止exact旧后端69780，启动已接受127组合JAR的formal17（PID47512／FILETIME134369806998561502）；H2 owner38980保持，前端未重启。JVM固定-Xms1024m/-Xmx16384m。

升级后53/53完整接口均HTTP200，49份与before逐字节相同；4份Vetting差异全部显式保留。发现列表16项旧字段逐字逐序保持，独立重算完整HTTP来源投影只形成1个候选来源组，法律问题数量仍null、法律等价仍unknown。报告JSON／DOCX／PDF的呈现变化及新快照编号仍审查中，不因合法JSON或HTTP200授业务／视觉通过。该实际接口包的findings.evidence分母为32，不得套用此前另一归档的47引文分母；69人工记录继续按本次before完整核对。after票 `.local/runtime-preparation17/api-after-receipt.json` SHA `537d90d56f237d89ba070c801641d4be785609fa4cdd0c5705d43d8a4abbe0d1`，全部差异在同根 `after53-comparison01/`。

VT02首阶段另一次37/37已通过，第二阶段已私有冻结但尚未编译／运行／采用；formal17不含该候选。Checklist理由相关性仍真实缺陷，已定位原始模型输出，契约候选不等于来源绑定或判断修复。SL七来源14页首native窗口准备中，尚未实际执行；所有版本高质量成果及DB／CAS／索引完整离线恢复仍未完成。当前无新真实Qwen请求，上一27B业务76/100 FAIL保持；最新浏览器、Drafting 2b／长身份／SCT-SCC最终逐页、复杂PDF及分阶段扫描均保留。报告GET会新增快照，任何后继升级必须重新保全SQL17之后写入。以下23及更早块保持原历史时点。
<!-- unified-progress24:end -->

<!-- unified-progress23:start -->
**2026-10-20：30路径候选已精确采用主树；新统一后端127/127及同源JAR通过，前端210/210、类型检查和生产构建通过。Drafting正常三DOCX＋NTT预览／正文编辑通过，11页身份／页码可见结果逐页正确；Vetting reader04新Word40页／native42页全部亲看，来源标题及17主题分页缺陷已修。**

127是本次统一组合，不替代全量套件或真实provider／浏览器／业务验收；原42回归和归档1另有独立票。Drafting预览102.969秒、24856输入pin保持、1转换、自然Job0；preview/export同字节、编辑仅改document.xml，SCT/SCC／2b／长身份等尚未通过。Vetting保16原finding／69人工记录／47引文，最新页面中copies自动理由与Checklist要求的相关性仍需追实际packet；当前APP-I-002=Generally/1、APP-I-007=该第15页Generally/2，旧初步定位不能混用。

SL用户要求覆盖所有版本高质量解析成果及数据库，七已取得来源及22214技术页位置逐版登记，完整解析／DB闭包／比赛离线恢复尚未完成。Qwen本轮0新真实请求，上一27B业务76/100 FAIL保持；VT02首阶段仍候选、后半未接。原件／DB／密钥保持本地忽略目录，受保护H2及正式服务未启停。按用户授权先做本轮commit/push，统一Goal继续active。逐项证据和本轮前端失败修复见[统一检查点](testing/three-module-checkpoint-20261020.md)；以下22及更早块保留历史时点。
<!-- unified-progress23:end -->

<!-- unified-progress22:start -->
**2026-10-20：Vetting reader03 Word40页／原生PDF41页已实际渲染并逐页亲看，内容保全保持，但发现孤立来源标题、审查主题跨页长段落及一项Checklist理由相关性待核，整体读者／业务尚未通过。Drafting预览03实际1failure，定位为验收配置误用已知不支持版本探测的Windows soffice.exe；正式配置原本已正确使用soffice.com。**

Word渲染34.016秒／40页、native raster6.093秒／41页，分别自然Job0、979pins保持、Job24GiB；原16finding／69人工记录／47必要引文保持。独立逐页票为 `advisory/reader03-native41-visual-review01/native41-page-review.json`（41页）与 `vetting/duplicate-publication01/reader-report-presentation03/reader-artifacts03-highcap01/drafting-word40-visual-review01.json`（40页），均在 `.local/e2e-20261020/` 下。native34/35/36的来源标题与首引文分页，40–41的17项主题仍为长段落，reader04在独有候选中修呈现；Word15 Generally/2自动not-fulfilled的two/three-copy理由不足支持对应条件指令检查，原因待源／绑定复核，不能据图片判定模型或adapter层。原16候选法律等价关系仍unknown，禁止自动合并或改人工记录。

Drafting terminal02因conhost预算1过窄而0JUnit中止，5held已退出且原失败保留；依据完整调用链把总预算改为1Java+4版本+1转换=6后，terminal03已实际186.563秒／单方法1failure／0error/skip／自然Job0／24834pins同。接口返回4013 CONVERSION_TIMEOUT，只有空profile-probe且无render目录，确认未进入PDF转换。既有document-engine-decision已明确Windows接受入口为soffice.com、exe版本识别会超时；此次属于测试配置准备缺陷，正在复用既有.com接受凭据作最小纠正，不再用整轮试验猜入口。三份正常DOCX生成通过保持，预览／正文编辑／逐页仍未通过。

VT02身份审查第一阶段已在私有候选实施共享只读resolver、绑定元数据adapter及纯协调器，尚未编译／执行／采纳；Writer与reader04按明确先后串接。Qwen观察31及采用清单已备，未新部署／真实ask；原业务FAIL保持。后继JVM继续16GiB堆／组合Job24GiB，不重跑已绿分母；正式16与受保护H2 owner均未启停，全部Root已启动窗口已接回终态。统一Goal继续active；2b／长身份／最终整包逐页／三模块最新浏览器／复杂PDF及分阶段扫描全部保留。
<!-- unified-progress22:end -->

<!-- unified-progress21:start -->
**2026-10-20：后继JVM统一-Xms1024m/-Xmx16384m；有组合Job内存限制的JVM／renderer窗口提高到24GiB。Vetting reader03已实际完成单轮37项回归全通过及另一次归档生成1项通过，原16发现／69人工记录／47必要引文保全。**

37项实际40.156秒、3884pins保持；归档1项实际35.641秒、3880pins保持，均exit0／自然Job0／0failure/error/skip，两个分母分列不累计为同一轮。Root独立重算归档原finding全字段（仅剥新增container）、job／coverage、人工Checklist，Word47引文逐字逐序、nativePDF47次真实出现逐序保持。归档nativePDF实际41页，尚无Word渲染或逐页视觉／法律业务通过；16候选是否独立法律问题仍unknown，不自动合并。原技术状态／裸body定位显示已修，121处正式归属未知限定仍保留；1处句间缺空格登记为编辑残余。接受票分别为 `.local/e2e-20261020/vetting/duplicate-publication01/reader-report-presentation03/bounded37-highheap01/root-acceptance01.json` 与 `archived-reader03-highheap01/root-acceptance01.json`。

全部Root已启动窗口已接回终态，旧7822在飞登记已清。Drafting正常三原件DOCX高堆通过保持，预览／正文编辑待terminal02同handle终态观察修正完成独审后单独释放；新Vetting Word render／native raster亦准备独立窗口。当前正式后端本已16GiB堆，不为资源改动重启；受保护H2 owner保持。Qwen31代码通过但尚未采纳／部署／新真实ask，原业务FAIL保留。统一Goal保持active，2b／长身份／最终整包逐页／VT02身份一致性／浏览器／复杂PDF与分阶段扫描等未完范围不缩减，旧低堆失败不改、不重跑已绿测试、不做人为低堆探针。
<!-- unified-progress21:end -->

<!-- unified-progress20:start -->
**2026-10-20：已按用户要求实际运行16GiB后继JVM。OER流式canonical哈希6项精确等价回归全通过；随后同三份NTT/SCT/SCC真实原件的正常生成链实际通过1项，三份DOCX、身份快照与账本均已导出并独立核对。**

canonical6实际32.781秒/6pass/0failure/error/skip/4799pins同；正常三文件实际74.219秒/1pass/0failure/error/skip/4794pins同，两者均自然Job0，Xms1024m/Xmx16384m。Root复算三份导出SHA、所有ZIP部件、story current/compiled/source哈希与三份共同输入快照，确认采用的测试身份贯穿三文件，源styles/fonts/numbering保持，69份实际产物保留。该证据限隔离MVC/JPA、真实原件及DOCX，不代表网络HTTP、浏览器、PDF逐页或法律业务通过；来源文件仍2a三模板，2b和其他身份长度等范围未完。

当前唯一Root在飞为Vetting reader03的37项16GiB回归，session7430，未得终态、不得重跑或先报通过；Drafting预览/正文编辑高堆包已备，须另行Root释放。新的JVM资源策略保持Xms1GiB/Xmx16GiB、组合renderer有cap时24GiB，取消人为低堆探针。Qwen31代码通过但尚未采主树/部署或真实ask，原业务FAIL保持。三模块/OER全部未验范围、历史失败和人工决定保留，Goal继续active。
<!-- unified-progress20:end -->

<!-- unified-progress19:start -->
**2026-10-20用户更新：后继本任务测试JVM统一-Xms1024m/-Xmx16384m（16GiB堆），不再用小堆反复试验；包含JVM与renderer并有Job内存上限的窗口使用24GiB总额。旧2GiB执行记录和失败原样保留；取消人为128MiB OOM探针，不改受保护H2 owner。**

Root实际读取主机总127.7GiB/当时可用78.67GiB，当前正式后端本已-Xmx16384m，无需为资源重启。600秒/fork0/单Root JVM、原件与来源/内容/自然退出校验仍保留；后继计划和runner预算需同时改为16384，不能只换Java参数或改历史票。Drafting单文件流式canonical哈希修复继续以原指纹等价为门，用充足内存推进同三原件正常链，不将旧2GiB失败直接归为部署失败。

Qwen GREEN03已实际31.719秒、31唯一方法全通过、0failure/error/skip、自然Job0，1014新pins及1925旧REDpins独立重核保持；仅一行全限定类型名修正，旧RED02双精确failure和GREEN02编译失败保留。候选尚未采主树/部署，真实27B业务FAIL不追认。Drafting身份40已过但正常三文件仍失败待后继；Vetting reader03两项内容保全Must已静态修正，37回归/归档新输出及逐页视觉未完成。Goal继续active，三模块/OER全部未验范围保持。以下18及更早块按当时状态读取。
<!-- unified-progress19:end -->

<!-- unified-progress18:start -->
**2026-10-20：统一Goal保持active。本轮Drafting身份资格单轮40全部通过；但随后正常三文件generate在隔离2GiB JVM实际堆溢出，三文件/预览仍未通过。Qwen观察双目标RED02精确复现且自然Job0；GREEN02编译缺LlmProfiles名称，0JUnit，不计31通过。**

Drafting身份40实际56.922秒/0failure/error/skip/4788pins同，主产品与64相同；normal3files实际65.328秒/1failure/自然Job0/4789pins同，POST generate返回5000，首个OOM在OerTemplateEvidence.inputSha完整canonical JSON字符串物化。已转同一OER链内最小流式哈希候选调查，不靠提高堆或跳过原件通过；所有部分产物和失败保留，previewbody未释放。

Qwen RED01产品目标已命中但runner终态观察失败，原票保留；后继RED02实际30.109秒/2精确failure/0error/skip/自然Job0/1925pins同，确实观察1次held handle pending到自然0。GREEN02实际16.969秒，缺import编译失败，准备仅名称解析修正的GREEN03，复用RED02证据不重跑RED。Vetting reader03两份未执行候选又查出渲染后去重误吞不同位置字段、删除具体未审主题两项Must，正在保全原字段和短主题范围；整体报告仍FAIL。三模块/OER/最终整包、真实模型、浏览器、复杂PDF及分阶段扫描范围全部保留；本轮0新模型/共享HTTP/SQL/服务启停，H2 owner未停。以下17及更早块按历史时点读取。
<!-- unified-progress18:end -->

<!-- unified-progress17:start -->
**2026-10-20：统一Goal继续active。Drafting正常生成链的页眉页脚集成候选已实际单轮64方法全部通过，0failure/error/skip，含5个真实原件守卫；尚未采主树或部署。Vetting新版Word/PDF已实际生成并保全47份必要引文关系，但读者整体仍FAIL。**

Drafting本轮46.640秒、自然Job0、5711输入pins独立重核保持；64包含原60与新4consumer，不与旧60重复相加。Vetting32唯一方法由原28通过与显示断言修正后补跑4通过组成，不能称单轮32绿；另归档生成1通过，16原发现字段/人工Checklist保持，Word47引文逐字逐序、nativePDF47均可提取。新nativePDF46页、Word未渲染。只读查读仍发现12处Unknown status: out_of_scope、1处未绑定body/3和重复限定语，先最小修呈现，再逐页视觉验收，不把页数减少当质量通过。

Advisory新增Qwen实际请求实体观察仍是两文件候选及未执行测试包，未新增真实模型调用；此前73回归及源码采用不代表真实模型业务通过。所有Root已启动执行均终态；本轮未启停活动服务或受保护H2。下一步继续身份40、同有效项目身份的三文件生成/预览/编辑、报告读者修复及Qwen有界回归。SQL16后新增写入须在统一升级前保全；浏览器、跨文件身份、复杂PDF/分阶段扫描等范围保留。以下16及更早块按历史时点读取。
<!-- unified-progress17:end -->

<!-- unified-progress16:start -->
**2026-10-20：统一Goal保持active。Vetting读者候选已实际完成缺陷复现和首轮32项回归：28通过、4断言失败、0error/skip，不能称报告已验收。原技术字段直出已被新测试稳定复现；后继仅修正已查实的目录前缀及窄列换行显示断言，产品候选不改。**

RED01在JVM前因config缺四预算字段失败，0JUnit，原票保留；RED02实际32.109秒、1精确产品failure，GREEN01实际39.640秒、32=28pass+4failure，两次均自然Job0且2929/2947输入pins保持。新版归档47引文Word/PDF及逐页版式仍未执行/通过，读者整体仍FAIL。原Drafting11页定向空白修复、Advisory73采源码的范围保持；新增Drafting正常生成集成及Qwen实际请求观察均仅候选，未部署或通过业务。

完整证据见统一Goal本次增量与读者版式记录。全部Root启动已接回终态，0在飞Root模型/测试；活动服务和受保护H2未启停。SQL16后写入须在统一升级前保全。下列15及更早块按历史时点读取，原三模块/OER/复杂PDF/扫描范围不缩减。
<!-- unified-progress16:end -->

<!-- unified-progress15:start -->
**2026-10-20：统一Goal继续active。Vetting截图所示整体读者版式仍FAIL；已查明技术审计字段、重复意见和空人工字段直出，正在修主体及附录，尚无新版Word/PDF验收或部署。**

Drafting10真实NTT生成1项已通过，单次渲染18.875秒、11页；Root和独立代理均看全11页，确认09新增的空白第5页消除，页眉页脚及NTT/1–11保持。归一化正文与09一致不等于精确原文或全版式验收；原blank2、其他五原件、业务身份长度和前端集成仍未验。Advisory正式归属有限校验已实际RED73（65通过/8精确失败）→GREEN73全通过，并精确采入源码，未部署、未重新调用真实模型，原业务FAIL保持。正式16及受保护H2 owner保持，后继升级仍须保全SQL16后的写入。

详细证据见统一Goal本次增量；读者要求见 `testing/vetting-report-reader-layout-20261020.md`。以下14及更早块按历史时点保留，不缩减原三模块/OER/浏览器/复杂PDF和分阶段扫描范围。
<!-- unified-progress15:end -->

<!-- unified-progress14:start -->
**2026-10-20：统一Goal保持active，正式16仍运行，三模块业务尚未整体验收。用户指出新Vetting报告像调试输出，整体读者版式明确FAIL，不能用0裁字等局部检查覆盖；正式五栏和附录均正在做最小读者投影修正，原始审计与人工决定保留。**

Drafting10已用同字节09原件输出复现目标RED；后继55项实际通过＋5项原件guard补跑通过，构成同336源码的60唯一方法通过凭据，原5skip及此前配置/编译失败完整保留，不能称单轮60绿。真实fixed NTT及空白页消除仍待生成/渲染。Advisory逐alias归属显示已实际63项通过并采入源码，未部署；明确正式条号的发布门仍候选，token及真实27B业务未通过。Vetting03已生成完整Word/PDF、JUnit1pass；原runner退出观察错误保持RUNNER_ERROR，独立产物审查不追认自然Job0。新Word61页/nativePDF60页已渲染，但整体呈现未接受，旧版进一步验收暂停，转用户最新读者版式修正。

详细状态及证据见统一计划本次增量；读者版式要求见 `testing/vetting-report-reader-layout-20261020.md`（testing目录内同名文件）。下面13及更早块按当时状态保留。后继升级必须重新保全SQL16之后写入，受保护H2 owner未停；最新整包身份/浏览器/复杂PDF和分阶段扫描等范围全部保留。
<!-- unified-progress14:end -->

<!-- unified-progress13:start -->
**当前增量（2026-10-20）：统一Goal继续active；正式16仍运行，三模块业务尚未整体验收。09页眉页脚候选已实际58项回归、1份原件生成和12页渲染；全部12页已看，但第5页无正文，仍FAIL且未采主树。Vetting report02实际因额外cmd子进程触发原有界监控而中止，未取得JUnit终态和完整PDF。下面12及更早块按记录时点保留。**

Drafting09实际GREEN58（含原54与新4，不能相加为112）、actual1均0failure/error/skip；renderer自然exit0、12页。源styles/fonts/pgSz/body margins保持，旧27entries中仅main/rels/types三项变化，新增header/footer，其余24项字节精确。Root逐页查看后另对同SHA PDF做12页geometry核对：项目页眉及合同号、完整HD控制码、March2020和NTT/1–12位置/字号一致；只有page5正文非空字符为0。票`drafting/native-format-candidate09/root-layout-review01.json`，明确layoutAccepted=false/mainAdopted=false。压力身份不是业务采用值；其余五原件、长名称/编号及MS Word尚未验。

Drafting空页定位到原静态页脚group4的source p202/p203（body直系p41/p42）。captureLayout→captureStories→applyLayout185→applyStories清空22的顺序，使原非空页脚段未进入既有empty-spacing处理，清空后仍占正文高度；相邻空段已压到1twip，紧后表格保留既有page_break_before。后继仅在经过安全门且成功迁移/清空的段落复用compactSpacing，不删段、不改边界或全局边距；仍候选准备，未执行。

Vetting report01实际1failure保留；其2074运行pins因collector跳过project目录没有覆盖914个pom/src，准备时曾比对不等于运行期pin证明。report02已改为2043pins显式覆盖全部914源码，唯一测试适配独立来自已批准VT01 DOCX证据索引16行/48cells，生产相对B03无变化。Root唯一执行02后，actual Job发现java63728/FT134369639827721209、系统conhost53396和系统cmd62664/FT134369640153361963，超过原exact Java+conhost上限而RUNNER_ERROR。2043pins同，cleanup三held均wait0退出且0error；无JUnit XML、无自然Job0通过票。已产生annotated-findings、cell-preservation和report.docx三份部分产物，没有report.pdf/replay-receipt，均不算报告验收。票`vetting/duplicate-publication01/b-report02/generation/execution/owned-receipt.json`。正查PDFBox字体扫描的首个cmd来源，优先用标准配置消除子shell，不放宽为任意cmd、不改旧失败或自动重跑。

Advisory精确引用反馈40绿/采源码/未部署保持。逐alias既有ownerStatus/semanticStatus显式显示候选已完成静态审查，生产限AdviceService三显示hunk；实际21alias离线绑定为14unknown、4物理container、3物理story，全部semantic unverified，正式clause/heading保持null。新增约10765UTF8B不能视为实际token准入；公开/私有Java replay和有界RED/GREEN执行配置正准备，0新模型/HTTP/SQL。实际27B消息36仍业务FAIL，不能以离线候选追认。

运行环境仍后端18084/PID69780、受保护H2 owner18082/PID38980、前端5175/PID16852。本次仅新增上述单次owned JVM，0模型/共享SQL/HTTP/renderer/服务启停/主树产品写入；执行session27721已终态，0在飞Root执行。上一进度问答仅核状态属no-progress，本轮新增实际失败与空页geometry证据，下一步据此修复；Goal不缩范围。跨文件身份、最终整包/浏览器、复杂PDF和分阶段扫描未完，SQL16早于新增写入，后继升级仍须重新保全。旧五入口及execution-state原字节保存在progress-snapshot13。
<!-- unified-progress13:end -->

<!-- unified-progress12:start -->
**当前增量（2026-10-20）：统一Goal继续active；本机活动仍正式16／后端69780、H2 owner38980、前端16852，无新增真实模型、共享SQL或服务启停。Advisory精确引用反馈已实际40项通过并采入源码，尚未部署；三模块业务仍未整体验收。下面11及更早块为其记录时点的历史状态，不覆盖本段。**

Advisory tests03实际XML已准确出现4项=3个唯一marker的目标failure+unknown-alias1pass，0error/skip；Root逐项核类型、true→false及115/141/111源行。原runner在JVM已exit1后遇终态image查询WinError5，仍保存RUNNER_ERROR、自然Job0未观察，不能补造；两个此前held PID/FILETIME均cleanup wait0确认退出、无错，5593pins及共享owner保持。独立产品RED采纳票`advisory/formal16-nested-citation-feedback-tests03/root-product-red-acceptance01.json`明确区分产品断言与runner终态错误；没有重跑RED或改旧票。

后继GREEN04只执行原40方法：31.891秒／exit0，40pass、0failure/error/skip，6519pins同，最多1JVM+1held系统conhost，实际raw Job自然归零、cleanup无错、共享两owner仍原身份。仅终态parent已exit、同held PID/FILETIME且fresh handle wait0时可用此前已验证image补分类，原快照保留、不修改active计数；活跃或新身份仍拒绝。票`advisory/formal16-nested-citation-feedback-green04/green/execution/test-verification.json`。

Root已把两处最小生产hunk及两份对应公共测试精确采入主树，生产原CRLF保持，标准引用验证／metadata completion／accepted-prefix／最终一致性门和base system不变。现能准确向repair报告缺少哪些alias，且明确必须回原来源核实，不为过检补alias、删check或把fail/missing改pass。采纳票`advisory/formal16-nested-citation-feedback-candidate01/root-main-adoption01/adoption.json`。正式16不含此修复；实际27B消息36仍业务FAIL，raw76/100及条件／引用／正式归属缺陷保持，不能把40绿说成模型业务通过。

来源首损调查确认wherever applicable和独立同编号替代句完整送达实际[6]，已存system也已有条件／限定与repair重验要求；最早可证损失在模型概括未遵从。既有ownerStatus unknown／semanticStatus unverified在parts.readingContext及lossless wire保留，最早正式措辞升格在raw第1/2/4条。后继仅在原逐alias模型视图消费已有归属状态，不新建真源、不猜条号、不灌oracle，也不靠重复泛指令宣称修复。调查票`advisory/formal16-source-cause-review01/cause-review.json`。

Drafting body-only08后核补充：第5页只有旧手工控制码／日期，没有正文，12页也不是合格版式。09的第二份独立normalization诊断修正旧手工footer位置过滤，07和08的归一化正文流一致；该诊断忽略空格／标点，不能当exact保真或source等价验收。`drafting/native-format-candidate09/existing-render-body-comparison02.json`。source-bound a3/a5及页眉页脚距离候选、公测／实际原件测试仍离线准备，未采主树／运行。Vetting B03已通过的24项保持，下一步复用旧完整report生成新的Word/PDF；原16findings与69checklist、Comments17=16成员+末尾Review summary行，summary精确授权变化另列，不能冒称只有16条前缀变更。B仍未采主树／部署。

DF01人工确认34HTTP／7检查通过及其他原件／代码证据见11；最终整包身份、逐页版式、跨文件身份审查、最新浏览器、复杂PDF及分阶段扫描均仍未完成。SQL16早于新增写入，后继升级前必须重新保全。全部Root已启动执行已接回终态，无在飞模型请求。旧11头及六文件原字节保存在progress-snapshot12。
<!-- unified-progress12:end -->

<!-- unified-progress11:start -->
**当前进度（2026-10-20）：统一Goal继续active；活动后端仍正式16／18084／PID69780，受保护H2 owner38980及前端16852均保持。正式16的1315项／97类、升级后44项完整API比较与隔离恢复F成功为既有实际凭据，不等于三模块业务验收通过。**

Drafting固定身份的人工兜底链已在正式16唯一执行34HTTP（4POST／3PUT），7项检查通过且0unknown：固定变量可见、临时项目元数据不自动effective、手工采用不立即改项目、错误类型与两类stale CAS保持原值、显式confirm才同步项目并推进snapshot、最终重读稳定。票`drafting/formal16-identity-http-plan01/execution/result.json`；不是原件识别、Topbar像素、图谱或最终文件验收。新测试项目必须纳入下次升级保全。

Drafting native-static-inline04保持54项及六实际原件全pass／0error/skip；六原件为2a和2b各NTT/SCT/SCC。六候选273页程序检查不等于逐页视觉通过，旧1pass+5error与renderer终检错误均保留。combined07一次Editor合并185正文动作及28story动作，test1pass、渲染16页；Root已见短条款独占页面及大空白，版式未接受。新增body-only08与07同原件／同bodyPlan／同Editor、0业务与0story动作，真实test1pass21.75秒、185全APPLIED、672段、原非空正文保持；与07main仅两story refs及22精确static清空不同。另行单次渲染18.625秒、12页，输入保持、自然Job0。原件同renderer13页且第2页本空白，08不保留该空白页；页数不作为合格标准。控制排除bodyPlan单独导致16页，新story及static迁移仍需来源样式／距离修复。票`drafting/native-layout-body-only08/root-render-observations01.json`；只详看08第4/7/11页，非全12页视觉接受。a3/a5及header/footer距离候选仍离线未采。

Vetting A已采源码、13项通过，防不同数量／时间主张互吞，正式16未包含。B02旧RED为夹具error保留；B03仅修真实存储的合成原件夹具，原件守卫不绕过。B03真实RED1在两原始成员发布后命中SOURCE_CANDIDATE_CONTAINER_MISSING，34.156秒；经Root核完整XML后另行GREEN24全pass／0failure/error/skip，42.172秒，两阶段2930pins保持、自然Job0。GREEN包括A13+B8+报告3，实际16条旧输出全字段不变、1个精确来源容器、legalProblemCount=null，各成员与人工决定保留。票`vetting/duplicate-publication01/b-candidate03/isolated01/root-*-acceptance01.json`。B未采主树／部署，旧真实重复业务FAIL不追改；新版Comments增加来源上下文后必须重新生成及逐页检查Word/PDF，旧VT01的44绿／56页不覆盖B。

Advisory真实27B消息36仍业务FAIL：21来源送达但只发布limits，未回答核心优先次序；本次实际付费2preflight+2answer=4，完整保存／历史及账本核对完成。完整39105B base system重建命中实际保存hash2d617cb3f3da0c63fdcc73652301b40b55c875ef46e15f79ff118d71211762b2；一次repair另加既有repair contract，不冒称逐次wire独立观察。两次1497字分析相同，raw冻结评分76/100，仍遗漏wherever applicable、给同编号替代增加不一致前提，且部分引用不足；published必需解释FAIL，其他未执行条件UNKNOWN，不因沉默给PASS。canonical正式条款owner仍unknown，literal1/2/4不能升级为正式归属。来源/system/ledger票`advisory/formal16-post-offline-review01/source-system-ledger-review.json`。

Advisory精确missing-alias反馈仍候选。tests01在JUnit前runner误判conhost，原票保留；tests02修精确parent+至多1个held系统conhost后已真实运行，27.016秒、JVM exit1、自然Job0、3747pins保持、共享两owner原身份。实际4项全assertion failure，不能算预期3failure+1pass：unknown-alias已被更早JSON enum正确拒绝，但新增测试错期待后一道validator文案。Root票`advisory/formal16-nested-citation-feedback-tests02/root-red-reconciliation01.json`，GREEN未运行；独有tests03只修该测试及失败目标区分，生产两hunk／引用门不放宽，尚未执行。模型业务FAIL与source未知保持。

OER03分节、VT01旧报告版式、DF01严格身份来源及Vetting A为源码后继修复，均不在正式16。最终身份／逐页版式、Vetting跨文件身份、最新浏览器业务、复杂原生PDF及分阶段扫描仍未完成。SQL16早于新增问答与身份项目，升级前必须重新保全写入；本轮新增真实模型／共享SQL／服务启停均0，所有Root已启动任务已接回终态。旧10头及六文件完整字节保存在progress-snapshot11；以下旧状态按历史读取。
<!-- unified-progress11:end -->

<!-- native-red-and-provider-e08:start -->
**本轮实际执行：页眉页脚候选03 RED因夹具不合法失败；隔离数据库E已真实建立连接，但历史API来源与数据库来源比较失败。活动仍正式15，正式16未安装，Goal继续active。**

03仅释放RED一轮，实际20.141秒／exit1／自然Job0，21项为9pass、0failure、12error、0skip，全部冻结输入保持。12项均在POI装载合成Word时因`/_rels/.rels`缺content type提前失败，未到两个产品Must断言；不能算预期产品RED，GREEN／六原件阶段均未启动。原03源码、XML、日志及release保留；Root独立票`drafting/native-story-editor03/root-red-reconciliation01.json` SHA `3adc01b08407ce22736f320a766a90c2a67a5d746b5c04dba6fae2ca569e89ca`。独有`fixture-correction01`修合法OPC夹具，不改原失败；后继必须Root逐轮核原始断言及终态，再决定下一轮。

E只使用既有D mutable clone的独立H2公开SPI，实际10.297秒／exit1／自然Job0，1229项immutable pins前后相同；12条非法路径与8条派生操作边界实际通过，JDBC为1attempt／1established，证明该路径已越过readonly初始化问题。JUnit实际1failure、0error、0skip，在`inspectAdvice:191`的完整历史`sources`比较处停止；仅已生成session、messages33/34和有效属性导出，完整23项业务导出未完成，不生成成功coverage或放行升级。原A/B/C/D四次error继续保留；合计五个inspection tests为1failure、4error、0pass，不把文件观察／失败attach诊断混入测试分母。E原票`.local/runtime-preparation16/provider-inspection06/execution/owned-receipt.json`。

E允许H2仅在D工作副本内部初始化／关闭写入，初始hash `e579ef565e9384df6c0f5f8d1bd548d7c4a87be536ae743f53e0df0fface2556`，末hash `f2c02928c7539fe000ea766868ca63b8bc86990c553e7a9e421718357f927671`，大小均6645993472字节；immutable原A及所有历史票未变。现直接用E已导出记录离线定位API投影与存储JSON差异，不重跑E、不复制或恢复数据库、不改ACL、不连接共享库。活动后端44596／18084、H2 owner38980／18082、前端16852／5175已重核仍监听；本轮0新增HTTP／模型调用／服务启停。其余三模块业务、最终生成版式、浏览器、复杂PDF／扫描及整包身份审查仍未验收。
<!-- native-red-and-provider-e08:end -->

<!-- filesystem-and-native-review07:start -->
**最新状态：D工作副本检查仍1error，正式16尚未安装；已定位本机Java文件可写检查差异，正在准备仅隔离检查使用的后继E，未释放新数据库连接。** D实际8.906秒／exit1／自然Job0，1186个immutable pins保持，工作clone初末完整hash也相同；同样在H2初始化提交处报readonly store，完整23业务导出未开始。A/B/C/D四次失败均保留，不能出成功coverage或升级。运行后端仍正式15，H2 owner未停。

Root以单独128MiB/30秒owned JDK观察实际0.688秒exit0/Job0，0数据库连接／0数据字节写入；A与D均Files.isWritable=false、File.canWrite=true、DOS/volume readonly=false，D现有clone的FileChannel WRITE句柄实际打开成功。两文件前后完整hash均保持。公开H2 2.1.214源码FilePathDisk.canWrite使用Files.isWritable，FileStore.open155-156据此强制readOnly，直接解释当前rw URL也降级只读的触发。源码来自Maven Central只读sources归档，未替换运行库。观察票`.local/runtime-preparation16/filesystem-observation05/execution/receipt.json`。后继E拟复用H2公开FilePathWrapper SPI，仅对独有D工作目录按实际可写能力判断，限定路径并做原A／外路径／相对路径拒绝自检；不替换默认provider、不改ACL／生产H2、不再复制／恢复，全部23比较与导出门保留。E尚仅离线候选／计划准备，需Root审pins后单次释放；不得把准备当修复成功。

DF02/03候选02独审固定manifest a660c354…、Editor4095643a…，发现2项Must：跨段complex field的cached文字可被static pair清空；NO_TARGET/PRESERVE的page flag可授权清空／重置而不建立替代footer/PAGE。报告`vetting/native-story-editor02-review02/review.json` SHA `a41e50fb1654a3101267aaf18135bcc80aa02312a96b4a72f48c67a8cf52ca7d`，补查SHA `f746449bcea401ccda42f5ca34176e98d5295302a8dce8f42a00943a7626eb3f`。02快照和初始manifest漂移均保留；后继03新增两个针对性回归（预期21核心），准备同测试RED/GREEN及六实际原件第三轮的新有界方案，尚0JVM/renderer/生成物/主树写。最终artifact集成和逐页版式仍未完成。

Advisory离线ledger/full-system工具已交付：18项明确synthetic自测通过，旧消息34完整effective system重建精确命中实际hash40258ecd…；冻结16同题目／预期aliases的39105B候选hash2d617cb3…仅为候选，未作为新真实观察。交付`advisory/formal16-27b-application-plan01/ledger-preparation02/handoff-verification01.json` SHA `c2c0d528e138297d0fd58871ba191006ef9b6515fd79a51e72ddfaf39c3bf212`。实际before ledger与新27B ask均未创建；原D成功门方案保留，D失败后需另立E成功输入计划。本轮0新增模型／共享SQL／服务启停，Goal继续active，原三模块及OER全部未验范围保持。
<!-- filesystem-and-native-review07:end -->

<!-- adoption-and-restore06:start -->
**最新实施增量：VT01报告版式5文件及DF01身份来源资格2文件已条件采入主树，均未构建为后继包或部署；活动仍正式15，正式16冻结JAR不变。** VT01生产源码与green05精确一致，112张原有逐页图片及41个引用pins在采入前重核；采纳票`vetting/vt01-format01/root-main-adoption01/adoption.json` SHA `74e69ab20026ebaa306ebc54cc281285feadd2e7a1043653ac2dbafb72081acc`。新增私有replay guard已实际双入口编译：A给明确输入／输出时5pass/0skip，B不给属性时4pass/仅私有replay1skip，两JVM自然exit0/Job0；A收据误要求fork0 XML属性而报FAILED_PRESERVED，该原票保留、不补XML、不重跑。Root已执行独立只读重算，纠正票`guard-entry-replay01/independent-reconciliation01.json` SHA `cdbf6454a88a0ffc1738faf9cd3290c6d5a38e3db681f9b4c255702879d9bd88`全部字段／断言吻合。这仍不是新后端HTTP导出或业务通过。

DF01 provenance同48项实际RED21pass/27failure→GREEN48pass，均0error/skip；原9项身份／adoption回归保持。损坏／非数组／null成员／来源型空数组不会再降为空手工来源，身份显示needs_review并退出effective，Project确认受控拒绝，其他值及历史产物原始内容保留。仅身份入口收紧，普通宽容helper不变；明确manual true加合法[]仍可首次确认。采入产品源码与GREEN完全相同；公共新测试仅删除私有heap环境断言与两个imports，39业务case／断言保持，此测试适配尚未编译，列后继正式17验证。采纳票`drafting/strict-identity-provenance01/root-main-adoption01/adoption.json` SHA `e9dc219998f4e19d5a7f75c0a5e82ff43d0e964c3232e5ca23760ff81c83410b`。

SQL16隔离检查A/B/C实际均1error，完整23业务导出未开始，不能出成功coverage或切后端。A在恢复后只读重开失败；B最小URL7.906秒在初始化报`Schema public not found`；C保留创建时identifier设置仍9.719秒报readonly store，其完整原始栈明确是`Database.<init>(358) → SessionLocal.commit → TransactionStore.endTransaction → MVStore.commit`。三个失败、原库与所有pins保留，H2 owner38980未停。已改为准备额外独有可写工作副本，让H2只在该副本内部初始化／关闭；工具SQL仍限既有固定SELECT，不能称连接只读。Root唯一逐字节复制已完成51.062秒，副本6,645,993,472字节，初始hash及原A前后完整hash均`e579ef565e9384df6c0f5f8d1bd548d7c4a87be536ae743f53e0df0fface2556`，未打开数据库。复制票`.local/runtime-preparation16/clone-inspection04/copy-receipt.json`；D执行代码／pins仍待审查与另行释放，不重跑Script或复制，不改A、不连接共享库。

DF02/03 native story Editor同一capture/apply/write链候选与Advisory typed ledger/full effective prompt decoder正独立准备；均0新增模型／HTTP／共享SQL。本Goal仍active，原有三模块业务、浏览器、身份整包审查、复杂PDF／分阶段扫描等未验项完整保留。
<!-- adoption-and-restore06:end -->

<!-- runtime16-restore-and-report05:start -->
**最新进度：正式16代码／契约回归1315项全通过，但尚未安装，活动后端仍为正式15。以下旧日期状态保留作历史，不覆盖本段。** 升级前44条完整GET、SQL16及30份外部原件备份均已完成；SQL16隔离恢复A实际exit1，JUnit为1项／0failure／1error／0skip。RunScript步骤执行后，在只读重新打开现成库时出现`MVStoreException: This store is read-only [2.1.214/2]`，尚未执行完整23项业务导出，因此数据恢复验收未通过，不能称已恢复可用。

A副本6,645,993,472字节已保留，SHA `e579ef565e9384df6c0f5f8d1bd548d7c4a87be536ae743f53e0df0fface2556`；后继B仅准备复用该文件、最小只读URL及运行前后全文件hash，不重跑Script、不修改原A失败、不连接共享库。最小URL能否解决仍是待验证假设。恢复成功门已补齐23项导出、typed/null/hash、有效配置及XML终态，并以独立好／坏夹具复核；这是工具修复，不能替代实际恢复通过。活动H2 owner38980未停止，后端44596／18084与前端16852／5175仍监听。

VT01报告版式候选已到green05：44项／7类、0failure/error/skip；冻结英文报告的DOCX渲染与原生PDF各56页均逐页视觉通过，17条Comments与69条Checklist每格式逐cell／顺序无差异。修复涵盖11pt字体、双层合并重复表头、续页裁字、序号裂行、表格孤词、label与引句／段尾分页及来源位置人类显示；原finding/evidence/JSON/审计raw路径及原业务FAIL保持。交付票`vetting/vt01-format01/main-ready02.json`，SHA `6e16ff043614a1d80a7e3d6a77bbd85fe470fb6efde1e84126d9f604d27b1108`。候选尚未采主树／部署，私有replay方法新增可选输入guard尚未编译；后继正式17须分别验证有／无输入入口，不能把green05追认成guard后的测试。其他样本、语言、MS Word及新后端HTTP导出尚未验。

OER03分节原始声明补齐已采主树，六实际原件31项通过；尚未构建部署，也不在正式16中。DF02/03真实生成页眉页脚及逐页版式继续实施。DF01身份来源严格资格修复正做隔离RED/GREEN；当前只确认代码风险，不追认活动数据受污染。DF01真实HTTP计划已纠正record的kind约定，driver SHA `732f040e817da44112d2fc3f6a1060732327935d012bcf8f118f9362ddc4ae36`，plan SHA `4455e44d051460c1afccf0f55a97ee7e42c77b59dbc2228c6e65096fe988cd81`，未运行。本轮未新增真实模型请求；27B正常Advisory／Vetting等待正式16安装与实际提示词核对。Goal保持active；浏览器、复杂PDF／扫描分阶段及整包身份审查仍未验收。
<!-- runtime16-restore-and-report05:end -->

<!-- formal16-preservation03:start -->
**当前状态：正式16已通过 A1314/96类＋B1/1类，共1315/97，0failure/error/skip；尚未安装，活动服务仍为正式15。** 同一冻结1517文件、A33/B39实际属性、四份原件副本和九份完整历史输出均有终态票。Root接回A、B自然Job0，合并票 `build/round16 integration01/combined-verification.json`，SHA `6e1e737ee0288e436f3c49c30673d895a16b44f378c111d0754b350e80393419`。新JAR SHA `4626bb141f311fa1eb28cd3c9d2ac5191a98b03a4e3543479eef674815b4f170`。本轮未新增真实模型请求。

升级保全已完成44条完整GET及唯一新SQL16：1,286,084,208字节，SHA `cb95962d2d62aff32e4230d41139bc15e200c4950f7410b42608c0e968c54e09`，SQL Job自然0、共享H2 owner38980未停。30份上传／隐藏原件共4,233,776字节已另行逐字节备份；SQL只含原件路径，不含原件字节。全新隔离库恢复与历史artifact BLOB、问答33/34、17packet、计数action及文件关联检查仍待执行，通过前不切后端。完整API比较40条严格字节相等，另4条仅允许已审定的身份功能精确转换；严格JSON比较已补重复成员、非有限数及bool/number边界，独审通过。

OER原生分节声明候选已在六份实际2a/2b原件复验31/31全通过，22sections、132slots、2010精确检查无差异；三份2a保留六项真实sourceBinding派生hash变化，18次独立重算吻合，不删hash后宣称旧字段零变化。该候选仍隔离，未证明生成或逐页版式。Vetting报告候选42项与两格式逐cell核对通过，但逐页视觉已发现Word续页表头裁字、序号换行及表格跨页问题；继续最小修复，未采主树或混入正式16。用户再次确认质量优先。
<!-- formal16-preservation03:end -->

<!-- unified-e2e-oer-goal-20261020:start -->
**2026-10-20 用户停止旧Goal后已创建新统一Goal，状态active：三模块端到端＋OER能力补齐。** 范围包括正式归属、条件／指导语／续段／编辑目标、页眉页脚身份、复杂PDF／跨页／扫描分阶段验证；沿同一native observation／canonical真源修首个损失层，不另建parser或旁路。文件owner、依赖顺序、当前原件与运行证据见[统一编排与验收计划](testing/unified-e2e-oer-goal-20261020.md)。质量优先，后继正常真实调用优先27B；Flash保留显式选项及质量对照，不因速度自动优先，不缩来源／条件／输出。旧失败、dirty源码、原件与历史证据保留；正式15仍在运行，后继修复未部署不追认生效。
<!-- unified-e2e-oer-goal-20261020:end -->

<!-- three-module-new-requirements-20261020:start -->
**2026-10-20 用户追加要求，已纳入本Goal且尚未验收：** DF01固定顶级项目名称／合约编号，识别后经产品用户确认替换项目显示并贯穿整个包；DF02按项目2b NTT／SCT／SCC原件核对并更新预览／生成页眉页脚身份；DF03逐页检查版式与页码；PR01核对Vetting／Advisory实际使用最新system提示词；VT01结构化报告与赛方对应文件核对栏目及版式；VT02审查整包项目名称／合约编号一致性，区分自身身份与合法外部引用。需求、验收案例、状态及证据按ID记录在[新增能力验收记录](testing/three-module-e2e-followups-20261020.md)。临时项目名不能直接作身份真值，识别不得静默改项目；原件与当前run保持，不追认已覆盖。
<!-- three-module-new-requirements-20261020:end -->

<!-- flash-vetting-live-progress-20261020:start -->
**当前增量（2026-10-20T03:48:41.173334+00:00）：真实 Flash Vetting 新 run 已成功提交并运行中，尚未业务验收。** run `a5681c88-5b6c-44e1-804a-0f5012192969`，实际4个来源/旧run预检GET通过、唯一POST返回HTTP200，绑定`qwen3.8-flash`及当前source snapshot；driver每60秒观察既有run，不重发。首次01预检失败仍保留为1GET/0POST。本次新增数据库写在SQL15之后，后继升级前需新备份。真实付费ledger/终态findings/99.8及来源断言待验，不能把17topic计划或51预计generation当实际次数。

Drafting 新null回归已真实RED：29项=28通过+1失败，失败用例覆盖六个可空关系字段；另外两条字符串`null`/foreign隔离及26旧测试均通过。最小修复GREEN进行中，主树parent提示词与本修复均未进入活动正式15。Advisory正常Flash ask及保存重读在本次Vetting付费动作终态后继续；三轮27次受控模型比较不代替应用闭环。Goal保持active。
<!-- flash-vetting-live-progress-20261020:end -->

<!-- formal15-installed-controlled-models-20261020:start -->
**当前核验状态（2026-10-20T03:35:39.928936+00:00）：正式15已实际安装，后端18084/PID44596，精确FILETIME字符串134369401181141747。** 同冻结1506文件的A1235/82与同target/JAR B1/1均全绿，合计1236/83、0failure/error/skip；A32/B38实际属性与自然Job0均有票。旧15首轮1219pass+8failure+8error由两测试旧反射签名引起，9处显式null/45bytes修复后复验，旧红轮不改判。升级前后39完整API body逐字节一致，SQL15为1272078624字节/SHA`3b75228304bfd549705818ceefba15be2f5a2eff397702a65968208ec11c2cd5`，仅逻辑备份未新恢复。H2owner38980未停；安装票`.local/e2e-20261020/runtime/round15-installed-verification.json`。

三模块同冻输入模型对照已实际完成3轮/27POST，0retry/repair/cap1预检；两个Qwen各9/9返回exactmodel/stop/严格JSON，MiniMax2/9返回、7次HTTP529未评分。原文、schema、应用契约与可用局部成果分别核验，不能把此对照当应用端到端或统计稳定性通过。详细逐项证据见[三模型受控对照](testing/qwen-controlled-model-comparison-20261020.md)。新的真实Flash Vetting应用run尚未提交；Qwen持久计数链真实运行仍待验。

Drafting按用户规则保留有来源的独立问句，坏关系另列待人工补齐。三轮Qwen回答暴露parent包含与标量依赖混用；一条parent契约提示已采主树（3158→3377字符），尚未构建/部署，不在上述正式15包内，也未改动原比较输入。新版实际浏览器切换仍因owned TaskSpace丢失未验；记账后继续其他测试。日常真实LLM继续Qwen，MiniMax只作本次对照；Goal保持active。
<!-- formal15-installed-controlled-models-20261020:end -->

<!-- round14-installed-and-controlled-models-20261020:start -->
**当前状态（2026-10-20T10:38:43.551853+08:00）：正式14已安装，后端PID61472／18084。** A1190/76与独立同target/JAR B1/38属性均实际通过，合计1191/77、0failure/error/skip；九份原件完整输出保持。升级前后26完整API响应逐字节一致，新SQL14为1266093696字节、SHA`0dcddc6afb02cc4b23eb15b19de9d038b9682cbcfba4a40d1d4b143ef4a5a568`，仅逻辑备份未新恢复。H2 owner38980未重启。安装票`runtime/round14-installed-verification.json`。活动目录已返回local、MiniMax和两个Qwen profile，27B/Flash均configured=true，两种`X-ConSense-Llm-Profile`头实际接受；这还不是模型推理或浏览器验收。原326error轮及B输出目录遗漏失败保留；B脚本已在发前创建新目录，仅复验1项，A未重跑。

Qwen usage-preflight后继19路径已采主树，隔离106项全绿，25为新policy、81为旧回归。与A1190的精确交集61，后继最小A应1235/82，加B1为1236/83；尚未构建／安装，活动14的Vetting/Advisory不能因此追认预算链通过。fresh Specification正常上传重解析、首次变量HTTP耗时及真实Qwen业务仍待验。外置浏览器旧space2已丢失，按ego技能记录未执行并继续其他任务。

**用户最新要求模型对照控制变量，期望两个Qwen型号改善MiniMax的质量与可靠性。** 三模型须用相同冻结来源／范围、题目、提示词、schema、共同温度及输出上限、同一runner版本；必要provider字段单列。首答比较0自动repair／retry／history，独立评价来源完整性、漏检/误报、引用/条件、错补事实及可用局部成果；官方答案／评价oracle只在模型外保存。首批拟3场景×3模型＝9次回答，尚未释放或执行，不以一次对照授予稳定性。MiniMax仅作同条件对照，日常测试继续Qwen。Goal保持active。
<!-- round14-installed-and-controlled-models-20261020:end -->

<!-- qwen-current-model-steering-20261020:start -->
**当前Goal模型指示更新：后续真实LLM调用使用Qwen，替换此前MiniMax。** 密钥来自环境变量`ConSense-Qwen-API`；前端明确提供`Qwen3.8 27B`→`qwen3.8-27b`与`Qwen3.8 Flash-Next`→`qwen3.8-flash`，Flash别名已由用户确认。embedding／OER沿原部署链，不能一并重指Qwen。旧MiniMax运行及失败保留；小JSON协议通过不代表活动三模块切换／业务通过。当前接入及计数缺证见[Qwen接入记录](testing/qwen-api-integration-20261020.md)。
<!-- qwen-current-model-steering-20261020:end -->

<!-- three-module-e2e-20261020:start -->
**2026-10-20 用户最新执行与 Drafting 产品规则：** 已明确授权依当前实现和文档持续测试、修复 Drafting／Vetting／Advisory 端到端链路，可启动／重启本项目必要前后端、使用本机 OER 服务及 MiniMax API。08:00 是进度验收节点，不是要求全部完成的期限。需要用户回答的问题记账后跳过，继续其他测试与修复；下方旧轮次的冻结、停止与调用预算按其历史范围读取，不阻断本轮明确授权。执行与证据入口见 [三模块端到端测试台账](testing/three-module-e2e-20261020.md)。

Drafting 已有人手兜底。变量不齐、原子关系不全、局部 JSON 截断或组装失败时，优先把已找到且通过来源／结构校验的完整内容作为可用待核结果交给用户，允许查看、人工补充、修改、保存并继续既有起草流程；不能因局部失败把所有已完成结果变成报错。缺损对象及依赖显式标为待补／未完成，原始失败保留，不猜补项目事实、不自动确认、不绕过原件绑定与编辑安全校验。

**BS 分判选择规则（用户同轮明确）：** 无论采用 NSC 还是 BSSSC，消防、电梯等 BS 分判类别都需要选择。NSC／BSSSC 决定所选分判的指定方式，不是这些类别是否出现、是否需要选择的前置条件；不得仅在其中一种指定方式下才显示这些选项。
<!-- three-module-e2e-20261020:end -->

<!-- oer-scc-p32-p57-scope-I49-20261020:start -->
**I49：修复 SCC 原生 PDF 第32页括号指导语编号清单被误作条款根、跨行 `Clause 7.4` 引用被误作标题；源码已采纳，活动服务未部署。**

第32页 `[Guidance Note:` 内的 1.–5. 粗体编号原被 `NormalPdfSourceGroups.marker()` 当根，真实 SCC8.7 在第一条指导语处提前结束。现按未闭合方括号捕获：括号内编号行保持为当前条款成员，直到 `]` 关闭；不按页码、字体或日期特判。第57页跨行引用（上一行以 `Clause` 结尾、下一行以 `7.4` 开头且同正文列）不再建根；标题仍按粗体／字号与原列证据判定。

真实 66 页保存观察复算（源 SHA `1bebab1a…`，365 组／480 issues）：SCC8.7 `body=29`、`end=pdf-page:32:line:34`（即 SCC9 标题），裸 `1..5` 引用列表为空；无裸 `7.4` 根，真实 SCC7.4 仍为完整组（`body=44`，止于 page21 line10）。SCC8.7 仍为 `partial_unknown_scope`，不把边界修正当整份完整；p57 只在该保存观察上验证。

验证：`NormalPdfSourceGroupsTest` 16 项全过（含两个新反例）；相关定向 99 项全过；全量后端 3640 项＝3482 通过＋14 failures＋9 errors＋135 跳过，23 项环境失败与基线逐类一致。0 OCR／模型调用；不部署。证据 `.local/oer-scc-p32-p57-20261020-I49/verification.json`（含真实数据 harness）；台账 I49。
<!-- oer-scc-p32-p57-scope-I49-20261020:end -->
<!-- oer-guidance-pdf-producers-I48-20261019:start -->
**I48：指导语证据覆盖 PDF 来源与全部 canonical 生产者；Word 成员经 retainedBlockIds 映射、按 offset 相交，`native_pdf`／`family` 按字面条款引用关联，仍不可比时显式声明，不改契约、不重生成，活动服务未部署。**

I47 只在 `normal_observed` 生产者的 Word 来源上命中。本轮：
- Word 证据成员是 coverage 段落 id（`docx-p:…`），chunk／pointer 用 `DocumentBlock` id；新增按 `retainedBlockIds` 的映射。夹具已改为真实 id 形态（`docx-p:g1` ↔ `g1`）并覆盖拆分块切片。
- 指导语、条件与 capture 组的 `memberRanges` 必须与所选 part 的 `[startOffset,endOffset)` 相交；>1400 字拆分块不再继承同一块别处的指导语（marker 仍按成员级）。
- `analyseGuidance` 允许无 `nativeDocxParagraphs` 的 PDF 覆盖度，只在 fileKey 为 NTT／SCT／SCC 时运行；分析结果（含失败）按 source 缓存。
- `native_pdf`／`family` 的 pointer part 用 `native-pdf-region:<sha>`，与 Java 成员 id 不可比；此时改用 **字面条款引用**：取 `adoption.clause.clauseId`，选择自身 `referenceCandidates` 或原文中标明 `Clause／SCC／NTT／SCT <编号>` 的指导语，`selection=referenced_clause_literal`。不按物理页或文字相似度推断。
- 两者都不可得时输出紧凑 `status=unavailable`；普通来源无命中不输出字段；`parts` 空值与空白 blockId 跳过。

验证：定向 90 项＝86 通过＋4 项原有条件跳过，0 失败；全量后端 3638 项＝3480 通过＋14 failures＋9 errors＋135 跳过，23 项环境失败与基线逐类一致。两个独立子代理分别核实 PDF／生产者可行性并做对抗审查；其 high／med 项（Word id 映射、失败缓存、逐 chunk 膨胀、空白 id、offset 级）已修。剩余边界：无条款引用的指导语对这两类生产者仍不可比；标准模板按既定范围不进审查／咨询语料；身份 pin 为文本＋结构化，未单独比较 coverage 代次。本轮只提交并推送源码／测试／文档，不部署。证据 `.local/oer-guidance-pdf-producers-20261019-I48/verification.json`；台账 I48。
<!-- oer-guidance-pdf-producers-I48-20261019:end -->
- oer-guidance-source-scopes-I47-20261019:start -->
**I47：OER 指导语证据按需接入 Vetting 与 Advisory 消费链；不新增解析真源、不改 candidateGraph／canonical 契约、不重生成，活动服务未部署。**

本轮修的是 I44／I45 之后确认的消费落差：Vetting／Advisory 只拿到指导语原文块，拿不到"指导→目标条款／条件／标记"关系。该结构只在 Drafting 模板路径生成（`DocumentParser.parseTemplate` → `OerTemplateEvidence.analyse`）；标准模板与指导语按既定范围不进审查／咨询语料，因此没有现成通道。

做法是不扩范围、不改契约：在请求内用同一份已持久化解析（`structuredContentJson` ＋ `parseCoverageJson`）重建 `ParsedDocument` 并运行 `OerTemplateEvidence.analyse`，只投影与本次选中成员相交的部分。
- Vetting：`OerModelMaterial.projectOrdinary` 在 `observedSourceUnits` 中新增 `observedGuidanceScopes`（`guidanceNotes`／`sourceConditions`／`markerCandidates`／`guidance_capture` 组），字段版本 `ordinary-word-guidance-scopes-v1`。
- Advisory：`OerModelMaterial.project` 在 normal 生产者下按 `documentId`／`originalSourceSha256`／`javaParsedSourceHash` 复核请求内来源身份（`AdviceService` 按 pointer 的 documentId 取当前文档；repository 缺失时不取），命中才挂同一字段。
- 证据不可解析、家族不支持或身份不符时字段保持缺省；不写库、不改 `parseCoverageJson`、不改持久化代次、0 OCR／模型调用。

验证：定向 133 项＝128 通过＋5 项原有条件跳过，0 失败；全量后端 3635 项＝3477 通过＋14 failures＋9 errors＋135 跳过。23 项失败与改动前基线（stash 两个产品文件后同批重跑）逐类完全一致，属既有环境问题（测试用 Python 解释器、进程／端口、SQL／临时目录），原样保留、不计通过。首轮全量另有 5 个 errors 是本轮引入的（部分测试构造 AdviceService 时 repository 为空），已加空值保护修复，原失败保留记录。

未覆盖：真实原件上的触发与耗时、前端与浏览器业务验收；`native_pdf`／`family` 生产者快照不含 candidateGraph，本字段对其不适用；标准模板指导语仍只在 Drafting 侧结构化。本轮只提交并推送源码／测试／文档，不部署。证据 `.local/oer-guidance-seams-20261019-I47/verification.json`；台账 I47。
<!-- oer-guidance-source-scopes-I47-20261019:end -->
<!-- oer-sl-version-research-20261019:start -->
**2026-10-19：按用户新要求恢复 SL 多版本技术调查，覆盖当前官网六个完整库；原件研究已完成首轮，不等于六版 OER 质量通过。** [SL 多版本技术部分调查](research/oer-sl-technical-version-investigation-20261019.md)记录官方 URL、每版 SHA／技术边界／书签与编号差异，以及亲看的 FIN 续表、FWP 材质修订和 ELE36 混合图文表单。官网 2024 Batch 2 rev 1 与比赛原件在 FWP3.1.5.030.B 两处材质要求不同，分别保留，不静默升级比赛来源。2026 `.10`、字母后缀、Building Services 和 TOL 编号须按各版 README 识别；书签深度及物理页范围不能跨版套用。新资料仅进独立版本对照区，SL PRE／图纸排除、训练及活动源集边界保持。旧“SL 延后”段落按历史读取；本轮 0 新 OCR／模型／训练、0 产品／活动服务／DB／索引写入。证据 `.local/oer-sl-version-research-20261019/summary-evidence.json`；单本台账 I46。
<!-- oer-sl-version-research-20261019:end -->

<!-- oer-native-pdf-source-scopes-I45-20261019:start -->
**I45：修复原生PDF标题／修订边栏、保修表所属条款和跨页共同条件；精确采纳2产品＋2测试，活动服务未部署。** 模板规则仍为 `native-template-rules-20261019-r21`，本轮修现有普通PDF来源分组和消费者，未新增解析真源。

亲看SCC原图并逐原生字形核验。第23页SCC7.6现在按完整标题字体证据建根；修订旁栏不再作日期根。保修表9条原生行和跨到第24页的6条共同起算条件归入SCC7.6(4)(d)，精确保留19行有序范围，截止(e)前；(e)及其i/ii恢复原父子关系。原8格、字形、坐标、来源及全部8个原生表方法组完整保持。单独选择跨格行亦沿明确方法组ID带回原完整表，缺失／空白／重复来源ID和外源链接不能证明完整性。

全66页保存观察首轮拦下第65页同类日期根，并发现第14／18／32／62页的普通正文／Guidance混合旁栏；第18页日期含空格，不能靠日期正则过滤。按已观察编号／正文列和独立相连旁栏窗口补齐，不按日期、颜色、文件名、页码特判。真实小字号条款、相隔旁注之间的正文和缺源／缺页／错坐标反例均保留检查。最终Java定向共215项，211通过、4项因未提供本地原件回放目录而条件跳过，0失败；保存全66页来源复算通过35/35门，实际普通来源选择／模型材料／严格JSON传输复验通过，canonical公开消费者另有32项契约回归通过。本轮没有新PDF解析、CPU provider、OCR或模型调用，不把回放耗时视为OCR速度。

原保存parse字节保持；3380总块（3182原生行＋198方法观察）、227798字形在分组前后保持。raw反序列化差异与build变更分开报告，routingObservation由验收helper单独保留原始admission字段，不冒称helper装入了该字段。I44的六个定位实际共享1个完整普通chunk，本轮按完整chunk哈希去重复算，原六条定位仍分别核验。新增材料回归中的本地原件回放用例若缺明确目录则保留条件跳过，不能记通过。

SCC第32页Guidance中的1–5数字清单仍被普通来源分组误作根，真实SCC8.7范围因此提前结束；已亲看原页并核完整输出，列入下一步，不称整份章节归属通过。最终同ID差异复核另确认第57页跨行Clause 7.4引用被旧规则误作标题，本轮跨页续接使第58页38行续文继续归到假7.4下，scopeComplete仍false；原文保持，父级错误未解决。下一步需同时修指导编号和跨行引用／标题区分，不能把这类传播记为整体结构改善。NTT剩余10枚真实修改标记的正式范围、1枚说明符号分类及原件NTT17缺括号保持；SCT40页扫描和SL跨分册长表仍分阶段。AoA/APL按已确认实际用途，Word暂收口。本轮不声称整份SCC或所有PDF语义质量通过，不授项目适用性或自动编辑。六入口旧文完整保留为后缀，单本HTML追加I45，历史I00–I44原字节保持。原件／模型／活动服务／DB／索引不写，892个main build/web产物保持，不提交／推送／部署。完整证据 `.local/oer-pdf-native-scopes-20261019-I45/verification.json`，同一本HTML `logs/index.html#I45`。
<!-- oer-native-pdf-source-scopes-I45-20261019:end -->

<!-- oer-pdf-scope-and-native-table-I44-20261019:start -->
**I44：NTT 单段删除目标与两套 BQ 发放候选边界已修；SCC 原生表格的完整单元和正式消费接缝已修。源码已采纳，当前模板规则 `native-template-rules-20261019-r21`；活动服务未部署。**

三子代理并行实施、原件审核和独立边界检查，root 整合。NTT 第3页的删除旁注准确连到完整(e)段208字符，并在下一条*2前结束；第3/4页两套BQ发放候选准确保留6/4个正文成员，不再把第5页候选吞到第12页。原13个标记字符/位置、11条指导、168块、24原始候选及8非目标页保持。4/11指导取得精确原件审核语法证明，只有(e)新增完整目标；另10枚真实修改标记及1枚说明符号仍缺正式范围/分类连接，不能归为只差项目选择。NTT17原件未闭括号保持。

SCC 原生PDF第23页4×2保修表复用原物理格进入现有logicalTable，再由完整原生单行/唯一完整单元片段连到普通材料；原文字、8格、字形和坐标不重写，不按几何或相似文字单独采用。新格型必须完整占位、无缺/重字形且恰覆盖原字形集合；完整门只在建组前执行一次，整行匹配也不能绕过。真实原件66页按当前身份链运行33个原生CPU批次，全部candidate_observed；3182原生块、正式全文及66页完整原生观察逐值保持。没有新OCR或模型调用。

最终Java定向333/333通过，I43原251用例身份/重数/通过保持；Python逐模块独立进程50/50通过，组合运行原有4个Camelot生命周期失败原票保留。最终冻结runtime的NTT12页原件/保存OCR回放及普通、Drafting读取通过；六Word和SCC原生PDF的保存证据复算，除三个sourceBinding重算字段外全值/全序保持。SCC最初同JVM在wire断言失败；已证明是DoubleNode与保留小数字面量节点的Java类型比较误报。使用同一保存parse单独复验，六份完整有序JSON的UTF-8字节严格相同，8格/字形/坐标/原引用均保；没有重跑provider，原失败未覆盖，不称为原JVM整轮通过。

**继续修的真实缺口：**SCC第23页修订边栏日期01.12.2022被现有原生条款分组误当根，真正SCC7.6没有成根，跨到第24页的六行共同起算条件虽原文完整，却没有形成截止(e)前的所属范围。这是编号/边栏与跨页续接的引擎缺陷，已进入I45并行修复，不是要求用户决定项目适用性。SCT40页扫描、SL跨分册长表及其他未验源页继续分阶段，AoA/APL维持已确认的比对用途。原件/gold/模型及活动服务/DB/索引无写操作，892个main build/web产物保持；不提交、推送或部署。完整证据 `.local/oer-ntt-scan-scope-20261019-I44/verification.json`，同一本HTML `logs/index.html#I44`。
<!-- oer-pdf-scope-and-native-table-I44-20261019:end -->

<!-- oer-ntt-scan-adoption-I43-20261019:start -->
**I43：NTT 扫描 PDF 的两枚星号、完整评分公式和旁注采用接缝已修复；本轮是原件复核后的真实保存观察回放，0 新 OCR／模型，活动服务未部署。** Word I41／I42 范围及模板规则 `native-template-rules-20261019-r20` 保持。用户最新要求三子代理并行，本轮分别进行原件与全文件回放、局部采用加固及独立边界验收，由 root 整合；下方旧轮次的 root-only 记录保留历史语境。

亲看原页并审核完整候选。NTT 物理第3／4页的 `*2` 各恢复一枚，第3页的 summations 亦按原件保留。第7页仅以完整公式替换整个误分表格，Corporate 8%、PASS 17%、10%技术评分分式和65%价格分式均进入正式结果；其余14个原主候选块及页码两侧横线保持。第12页只替换完整旁注，保另14个原块及空资产上下文；原件NTT17本来缺右括号，保缺失并明确不完整，不采用备用整页把装订孔误读成 C. 的错误。

复用既有 dual observation → source review → canonical 完整单元 → 正式 regions → ordinary／Drafting 链，没有第二套解析模型。整页审核必须覆盖该候选全部块；局部采用必须逐项覆盖整页原块的保留／替换，异类旁注不能吞正文，细小脚注不能替整表，单个误分表格转整公式须明确重分类。相邻框交叠只接受绑定实际输入、同变换、精确块对与交集的源审证据，不改框或加容差。未审核／歧义输入保原行为。全文件配置新增 `sourceReviews`，按双run完整身份精确选取该页审核记录，防止单页规则误套其他页；重复、非法或混用配置在provider前拒绝。

同一当前冻结Java runtime、同一原件完整12页执行修前／修后对照：8个非目标页完整blocks、文字与页组精确相等；24个完整双候选对象保持，第7／12页28个旧正确主块的文字、原框和provider观察保持。168→168来源块、11→11指导，标记11→13仅是补回漏读，不是准确率。实际Paddle解码、原件解析、普通材料及Drafting完整读取的正文、blocks和七类证据均保全，canEdit=false。成功对照两次共24页保存观察回放，墙钟含编译25.891秒／17.016秒，不作为OCR速度对比；另一次helper内存MissingNode与持久化null误比的失败保留，实际总执行三次／36页。

最终Python七模块156项全部通过，旧117身份与通过保持；Java定向251项全部通过，未重跑本轮全后端宽回归。保存了旧review未采用、局部替换吞表、bool坐标／异变换、单页规则误套、helper及环境失败的原票。只采纳4产品＋6测试路径，无新依赖；旧未审核页输出另以原main出口逐字段核对保持。原件、模型、活动服务／DB／索引及892个main build／web产物保持，本轮不提交、推送或部署。

**仍需下一步：**扫描NTT的13个标记中12个精确作用范围仍unknown，另1个是说明性符号；11条OCR派生指导的来源语法验证不能因文字恢复自动升级，NTT17原文缺闭括号继续保留。SCT40页扫描版继续分阶段；SCC正常上传会传来源身份，旧native-only helper的identity_unbound不代表产品整体断路，物理第23页真实保修表及第24页共同起算条件待正常路由验收；SL长表仍需跨分册原件核验。AoA／APL沿I42实际比对用途，不重开完整表单结构要求。完整证据 `.local/oer-ntt-pdf-quality-20261019-I43/verification.json`；单本HTML继续 `logs/index.html#I43`。
<!-- oer-ntt-scan-adoption-I43-20261019:end -->

<!-- oer-pdf-restart-I42-20261019:start -->
**I42：按用户最终用途收口 AoA／APL 文本，修复 SCC 原生 PDF 第13页两处精确删除词组关联；源码已采纳，活动服务未部署。** 当前模板规则 `native-template-rules-20261019-r20`，旧代次须重新分析，不能只改版本号。root 独自完成本轮，没有重启子代理。

AoA／APL 只要求保页眉页脚、正文和可定位的大致分组，支持项目名称／合约编号及 APL 的 BS 分包名称与 Drafting 对应变量比对。已重验两份原件 SHA、逐看 APL 三页及 AoA 身份页；以保存的真实识别结果经当前 ordinary 消费复算，AoA 43、APL 16 个非空文本块全部保留，各9段材料的文字、anchor、条款与来源身份保持。AoA 合约编号20250101和完整项目名称、APL 同一编号及三类专业标题均有来源定位。APL 这版未写项目名称、公司名称栏未填，保留原件未提供；本轮未读取项目实际 Drafting 值，不冒称业务一致性已通过。旧57／74／11及19个Roman空位保历史，不再阻塞当前用途。

亲看独立版SCC PDF物理第13页，按原指导把 Option A/B 的条件与当前正文中待删的引用文字区分。补齐 `delete the word(s)` 语法、引号内条款号与条件引用不作删除条款定位、前置标记的双行原生字形范围；显式 in/from Clause 目标仍按指定条款找，保同源／同页／同坐标系／行距／缩进／字形检查及重复匹配拒绝。两组精确引用分别恢复，项目Option选择与自动编辑权限不作推断。

相同保存的66页观察完整复算并经实际 Drafting reading／p54 observation bind；3,182来源成员、18指导、31条件、208旧组、其余59标记整值保持，只新增2组、更新2个标记，unknown11→9。余9个仍是6个正文局部边界未明＋3个目录副本。六Word保存完整观察的证据除重算sourceBinding外逐值逐序相等；这是规则／消费复算，未重新OCR、未新跑原件解析或模型。66页视觉缺口、nativeTable identity_unbound以及NTT/SCT扫描问题保持原状态。

先复现3个RED，单独语法修正剩2失败、目标修正剩1失败，双行修正后通过；最终定向237全过，另含11种来源／布局／歧义反例。完整后端3636项＝3521通过＋115原条件跳过，0失败／错误；I41原3631用例身份重数、3516旧通过及115完整skip签名保持。源审汇总器首次误把无ID的issue当ID对象导致KeyError，修正汇总方式后全量核对通过，该工具失败单独留证。

仅采纳1产品＋1测试，沿用既有观察→模板证据→普通／Drafting消费链，无新依赖。原件、模型、活动服务／DB／索引、892个main build/web产物及I00–I41历史保持；未提交、推送或部署。本轮完整证据 `.local/oer-pdf-restart-20261019-I42/verification.json`；单本HTML `logs/index.html#I42`。
<!-- oer-pdf-restart-I42-20261019:end -->

<!-- oer-apl-aoa-purpose-scope-20261019:start -->
**2026-10-19 用户最终确认：APL／AoA 按实际比对用途验收。此范围覆盖下文更早的全表单研究要求。**

- **APL：**核对 BS subcontractor 名称、项目名称、合约编号是否与 Drafting 对应变量一致。
- **AoA：**核对项目名称、合约编号是否与 Drafting 对应变量一致。
- 两份保留可读取的页眉、页脚、正文及大致章节／分组关系，能回查来源并支持上述比对即可；不要求逐格还原、重建全部空白填写位或完整表单模型。
- 旧 57 字段／74 写区／11 关系，以及 APL 的 19 个 Roman 编号／空行结构，保留为历史研究和诊断证据，不再作为这两份文件当前必需的完成门。缺失或无法识别的目标内容保留无法核对，不能记作一致；原件没有的项目名称等内容不补造。
- 沿既有原生／OCR观察与普通／canonical链使用原文、页号及位置，不另建解析真源。Drafting 当前身份目录为 `contractTitle.number`／`contractTitle.title`，BS相关目录为 `subcontractors`；按实际对应变量核对，不新造字段或把界面项目名称自动等同合约名称。

Word 工作暂按 I41 收口。PDF 新一轮由 root 亲自从原件、当前路由及正式输出重新定位；既有子代理已停止追加任务，不沿用旧分工。其他 PDF 的独立质量要求不因本条自动关闭。
<!-- oer-apl-aoa-purpose-scope-20261019:end -->

<!-- oer-word-followup-I41-20261019:start -->
**I41：已修复标准 NTT 未闭指导误伤后续条款，并补齐标准 SCT／SCC 七个未知标记的原生指导／字段上下文；源码已采纳，活动服务未部署。** 当前规则为 `native-template-rules-20261019-r19`。下方 I40／r18 及更早内容保留为历史，旧证据须沿既有重分析流程生成新代次，不手改版本或迁移旧观察。

直接复查原 DOCX ZIP/XML 及既有同源页图。标准 NTT 17 的未闭边注原来沿旁栏继续收进第18条及后续的9个纯空段，导致18、18(a)、18(a)(i)、18(a)(ii)、18(b)五个独立范围被误降级。现在仅在同来源、同原生表、不同明确编号边界，且旁栏后缀全部有原生纯空段事实时收窄；非空续文、未知payload、同号续表、异表或不同part修订均不裁。指导保前4成员，原文缺闭括号、capture/sourceSyntax=false及NTT17 partial均保留。标准NTT由62完整+6 partial变为67完整+1 partial；六Word总计1842完整+8 partial，范围总数1850不变。

七个未知marker只补上下文，不授修改范围。标准SCT5的指导确实存在，但指导中的Bills与正文Bill有原文字面冲突；保同原生行指令关联并明确未对齐精确目标，不模糊删除。SCT7(1)的Mr/Ms连回已有双选项字段与Project Architect角色旁注，项目选择仍未知。标准SCC7.302、8.304(xiii)、22.305五枚星号连回同条款的Only adopt/PQS指导与条件，具体局部删改起点仍未知。159 marker中152个其他对象整值保持，原7个仍unknown；99指导、7216来源成员、1181组、191条件的身份顺序保持，只有NTT同一指导/capture/condition三对象裁掉已证空尾。

固定27原Word重新解析，墙钟27.062秒；34943原生成员、15611内容块、5042来源范围身份与顺序全部保持，26份完整普通JSON精确不变。六模板真实解析、Drafting全文读取及4份有指导文件的具名观察绑定完成，解析/阅读71.911秒；2份无指导项目源按原件缺少处理。新NTT18家族五正例实际完成ordinary/canonical→Python本地CAS/registry→Java材料/compact全链，0失败/未执行；NTT17旧负例只作为I40历史证据，不计本轮新跑。标准模板的隔离contract_appendix回放不构成Vetting/Advisory业务采用。

最终定向217全过。后端组合回归3631项=3516通过+115条件跳过，0失败/错误；I40全部3613旧用例身份/重数、3498旧通过及115完整skip签名保持。首轮宽回归447.203秒因root启动配置漏离线Python/graph fixture与largeUtf8开关，保留3 errors/额外skip原票；仅原5套件用I40原配置重跑122/122通过，97.813秒，按整套件替换构成组合验收，非第二轮全量实跑，重叠不相加。

剩余来源问题具体保留：NTT17原指导缺闭括号1个partial；项目SCT证书E手排标题无原生heading/outline/编号或正面布局角色，7个partial。已查看原件/styles/numbering/派生页，27原件反例证明不能只靠Normal字体和缩进推断标题。SCT的Bills/Bill冲突、Mr/Ms项目选择及SCC的PQS局部边界仍各自待核。只读查看SCC PDF第16页核对删改指导，本轮无新PDF解析/扫描OCR/模型调用；PDF视觉缺口及NTT/SCT扫描分阶段范围保持。

仅采纳1产品+4测试路径，无新依赖；六份入口文档追加本前缀，同一本HTML追加I41，I00-I40历史原字节保持。原件/gold/模型/活动服务/DB/索引和892个main build/web产物保持；不commit/push/部署。完整证据 `.local/oer-word-followup-20261019-I41/verification.json`，单本台账 `.local/oer-recognition-evolution-20261015/logs/index.html#I41`。
<!-- oer-word-followup-I41-20261019:end -->

<!-- oer-template-closure-I40-20261019:start -->
**I40：标准／项目版 NTT、SCT、SCC 的原生来源范围及 Drafting 读取接缝已修复，最终八个代码／测试路径已精确采纳；活动服务未部署。** 下方 I39／r17 及更早段落按历史时点阅读。当前规则为 `native-template-rules-20261019-r18`，继续沿既有 OOXML／PDF native observation → sourceClauseScopes／OerTemplateEvidence → ordinary／canonical → Drafting 来源读取，不增加第二套解析器或技术栈。

六份 Word 分别按自己的原件、版本和原生 XML 核验。已修复续表与重复条款混淆、Alternative／Option 分支末界、嵌套表格误作旁栏、大小写 Roman／字母及插入后缀、显式清单和共同尾句、项目 SCT 两条填写指导的漏捕。最终消费还查出原生纯空段在条款和分支里的角色不一致，以及标准 SCC 的 source-list 越过下一 Option B；只补原 XML 正面证明的纯空段，并在共同尾句推导前应用已证分支末界，列表自身与下级范围同时裁到真实排他终点，严格包含校验保持。13 个分支共补 124 个已证空段，56 处原包含冲突归零；被原件审计拦下的 runtime11 及定向反例失败均保留。

最终固定 27 份 Word 真实重新解析，墙钟 27.360 秒。I39→最终直接比较证明 34,943 个原生成员旧字段及 15,611 个内容块、原文通道和顺序保持；21 份非目标文件仅新增精确的原生空段事实，其余完整旧 JSON 保持。六模板来源范围由旧 1,788 个（1,263 complete／337 ambiguous／188 partial）重组为 1,850 个（1,837 complete／13 partial）；全部身份重绑、续章合并和范围变化有原件账本，不能把数量差当准确率。最终标准 NTT／SCT／SCC 为 62+6／218+0／700+0，项目 NTT／SCT／SCC 为 66+0／232+7／559+0，前数 complete、后数 partial。文件级状态仍为 22 PARSED＋5 PARTIAL。

最终六 Word 真实模板解析与 Drafting 完整读取耗时 71.968 秒；4 份有相应指导的文件完成 named observation bind，2 份按原件不存在保留 source-absent。相同完整保存观察的 r17→r18 对照为 97→99 条指导、159 个 marker 保持、1,177→1,181 个 group、unknown 9→7；7,216 个来源成员保持，19 个完整变化对象逐项留证。该对照隔离规则变化，没有重跑旧 parser 架构。标准 SCC 的 ten、项目 SCT 的法例空位及五个原始方框字符共 7 次实际 native bind 成功；五个方框使用独立原件复核坐标，不授自动选项集合识别或项目勾选结果。

独立版 SCC PDF 真实读取 66 页 native 层，40.047 秒；SCC7.3(3)、(6)、(7) 与 SCC22.1 四个重点跨页范围有完整来源成员和排他终点。PDF 的 18 条指导、61 个 marker、208 个 group 独立保存，不能借用 Word 版同号替代。实际 Drafting 阅读及 p54 observation bind 完成，完整六类来源字段相等，原始 reading／request／result 三份 gzip 均已落盘，canEdit=false。PDF 仍 PARTIAL，66 页保留 ocr_failed：本轮显式关闭 OCR，逐页 short／corrupt／form 触发为 0，但 vector gap 为 66 页、image gap 为 1 页；nativeTable 的 identity_unbound 是独立未执行原因。两种 synthetic DOCX 验证该 PDF 版内容未来以段落或表格边注 Word 提供时的既有路由兼容；当前没有该版真实 DOCX，不以合成样本冒称原件验收。

固定 41 用例保持同一 caseId／rangeId／selected seed／六文档，40 正例＋1 精确 partial 拒扩。仅 4 项期望按已证原件末界更正，19 次移出的旧 witness 原对象保留；独审从六个 ZIP part 核对 1,005 次 witness／990 个唯一段。最终普通／canonical → Python 实际 CAS／registry → Java 最终材料及 compact 全链为 40 个完整范围正常保留、1 个不完整范围按预期拒绝扩大，0 失败、0 未执行。Java 前段 63.485 秒、Python 120.625 秒、Java 最终读回 40.250 秒；保 2,944 个来源单元、2,835 个可检索指针和 109 个非检索单元。这是明确隔离路由下的来源保真／消费验收，不授模板进入 Vetting／Advisory 业务权限。

最终定向 250 项＝246 通过＋4 条件跳过，38.985 秒；完整后端 3,613 项＝3,498 通过＋115 条件跳过，0 失败／错误，461.484 秒。旧 I39 的 3,535 个用例身份和重数、3,420 个旧通过及 115 个完整跳过签名保持；定向原 4 个跳过的完全相同用例在完整回归中均实际通过；两轮重叠不相加。原 helper 身份差异、消费失败、定向失败和来源门拒绝均保留，不把它们改记通过。

保留项具体为：标准 NTT 原指导缺闭括号影响 6 个来源范围；项目 SCT 证书 E 的手排标题缺绑定布局角色影响父项及六个子项，共 7 个来源范围。人已查看同源派生页，但没有把人工阅读冒充自动布局角色。剩余 7 个 Word marker 的精确指令／目标范围证据不足，完整原文、位置和上下文保留。项目 SCT 整份 PARTIAL 另来自 11 个签署栏原生 pict 警告，与 7 个范围问题分开。NTT／SCT 扫描 PDF 继续分阶段验证；完整来源语法不授法律适用性、项目值、自动编辑或语义评分。

原件、gold、模型、活动服务／DB／索引及 892 个 main build／web 文件保持。没有 main 编译、真实 OCR／模型调用、commit／push／部署或 H800 操作。只给这六份入口文档加 I40 前缀，并更新同一本 HTML 的 I40，I00–I39 历史原字节保持。最终总门 `.local/oer-template-closure-20261019-I40/verification.json`，采纳凭据 `adoption-result.json`，来源汇总 `source-audit/summary12.json`，完整语料链 `final-execution/final-corpus-map12-02.json`；同一本 HTML 入口 `.local/oer-recognition-evolution-20261015/logs/index.html#I40`。
<!-- oer-template-closure-I40-20261019:end -->


<!-- oer-pre-source-review-I39-20261018:start -->
**I39：PRE 的剩余可解来源范围问题已逐原件修复，并精确采纳六个代码／测试文件；活动服务未部署。** 本轮直接修前基线是 I38，同一原件、同一 27 份 Word 分母，沿既有 OOXML→来源范围→normal／ordinary→canonical→材料链修复，不新增解析器或技术栈。

亲审原 DOCX 的正文、样式、编号与划除文字，并查看既有同源派生页图。Programme 的字母／Roman 混排与公共尾句、RGE 19(a) 的紧凑 `iii.Any`／`iv.Temporary`、BIM Coordinator／Modeller 两套编号重启、Remarks 与 QCS 局部编号、Safety ix 的树木事故与统计尾段均已有原件依据并已修正。RGE 19(a) 保完整 6 成员至 b 之前，Safety ix 保完整 27 成员至下一 x 之前；完整子范围的父范围必须真实包含其全部成员。页图只辅助布局，不作为 Word 权威分页；代码未使用文件名、固定页码或答案白名单。

PRE 的 2,937 个旧范围 ID 与相对顺序全部保持，删除 0；原 52 个 partial 全部收口，新增 100 个有原件证明的完整物理范围，最终 3,037 个来源范围完整。另对 96 个旧 complete 的真实边界／父归属错误逐项举证后修正，其余 2,789 个旧 complete 整值保持；本轮 248 个变化对象均逐源审核，不用数量增加冒充准确率。27 份 Word 的 34,943 个原生成员、15,611 内容块及全部非范围字段逐值逐序保持，其余 26 份完整输出与 I38 原字节一致。最终材料修复后的 27 份输出又与已源审版本逐字节一致，实际解析墙钟 27.281 秒。

完整消费回放还抓到两处共享损失，现以两行产品改动修复：合法的“未声明位置”null 不再变成空对象；脚注 XML 摘要在二次投影后不再丢失。非法位置类型仍按原校验拒绝，原 XML 不额外进入模型材料。首轮 96 用例的 97 处字段差异是两类缺陷，原失败完整保留；最终全链逐值核验为 完整96用例经普通材料、canonical、Python存取后读回及最终Java材料核验：93个范围正常保留、3个精确原文编号冲突拒绝，0失败、0未执行；两轮材料的旧97处损失均逐位置恢复，其他材料字段保持。Java 前段 643.657 秒、Python 完整 CAS／registry 存取后读回 318.218 秒、Java 最终材料读回 379.344 秒。Python 保 10,930 个来源单元、10,778 个可检索指针与 152 个非检索单元，完整图、原文、范围、父关系、原生元数据及压缩传输均保全。

最终宽回归 3,535 项＝3,420 通过＋115 条件跳过，0 失败／错误，473.407 秒。原 I38 的 3,497 个用例身份与重数保持，3,382 个旧通过仍通过，115 个完整跳过签名保持；新增 38 个独立用例。定向 111＝107 通过＋4 跳过，37.516 秒，与宽回归重叠不相加；该 4 项在宽回归同 ID 实际通过。旧失败、主动中止、启动前 shell 参数错误、同源门拦下的错误候选均保留，不计通过。汇总脚本初次还因历史凭据缺可选字节数字段而拒绝，实际文件路径／SHA一致；仅修记录规范化比较，仍核真实文件及任何已声明字节数，首次失败保留。

真实源异常继续保留：设计责任两个 b、投影机三个 ii、跳号及原生编号与派生显示不一致，共 7 组／8 对精确来源证据；不擅自替原件重编号。示例图片与 Photoshop 对象按已确认范围保连接、位置、资产和上下文，PRE 整份仍 PARTIAL；27 文件状态仍 22 PARSED＋5 PARTIAL。其余文件 337 个歧义范围、188 个部分范围、7 个未知模板标记及分阶段扫描 PDF 缺口不在本轮冒称解决。

六文件精确采纳后，其他 1,722 个 baseline 文件及 535 个 main build／web 产物保持，随后只授权同步三份入口文档并追加同一本 HTML 的 I39，I00–I38 历史字节保持。真实 OCR／模型调用 0，无活动服务／DB／索引、commit／push／部署或 H800 操作。本轮证明来源保真及所查离线消费链，未授法律适用性、自动编辑或模型语义评分。完整凭据 `.local/oer-pre-source-review-20261018-I39/verification.json`。
<!-- oer-pre-source-review-I39-20261018:end -->

<!-- oer-source-scope-quality-I38-20261018:start -->
**2026-10-18 I38 最新状态：Word 手工组合编号、跨原生标题的条款范围及消费接缝已修复并精确采纳源码。** 本轮沿同一 OOXML→来源范围→normal／ordinary→材料链，不新增独立解析器；下方 I37 及更早内容按历史时点阅读。

G304 区分主项4(a)与同号续项5(d)、16(c)，保留原始tab／NBSP／缩进声明；第2条、第19／20条及新增来源区间按原XML核验。S303第3条完整保留(a–d)、Guidance、4×2表及共同尾句，到4(a)排他结束；既有LibreOffice衍生页图显示尾句跨第4至5页，不冒称Word权威分页。S304／S305／S306原先标complete却只保到Guidance开头的第3条，现补齐指导闭合和后续五年／十年期子项；原生标题、父关系及来源成员不改，物理条款与原生纲要分别表达。

跨原生范围只在完整来源证明及精确nativeOutlineRangeIds绑定后参与选中上下文；原引文不扩大，非法／冲突／不完整范围仍unknown。优先级触发前验证来源、成员连续序号、排他终点及false权限标志；普通／canonical共用范围选择规则，compact完整保全选中结果。

固定27份Word最终重新解析，墙钟19.312秒；34,943原生成员、15,611内容块、全部非范围字段及原生纲要逐值逐序保持。原4,876个范围ID及相对顺序保持，删除0；新增4个范围、修改6个已有范围，均逐原XML独审。仅三份保修变体中经原件证实的假完整范围允许修正，其他旧完整范围整值保持；22 PARSED／5 PARTIAL不强转绿。

首版曾误降53个旧正确范围并污染8个旧partial理由，已被同源门拦下且未采纳；精准修复只在原范围内检查真实同号续项，不用新窄语法否定小数子项、空格字母项或别章正文。原RED、序号哨兵反例及compact测试的Java数值节点宽度误判保留；后者复用完整有序JSON字节比较，未改产品换绿。

最终定向40项全过；宽回归3497项＝3382通过＋115条件跳过，0失败／错误，重叠不相加。5份真实来源、23个明确来源用例完成Java→Python生产器／本地CAS和registry→Java材料／compact回放，所有目标范围、成员和原边界保持；这不是模型语义评分或活动服务验收。OCR／模型调用0。

来源物理区间完整不等于法律层级、项目适用性或自动编辑批准；既有7个未知模板标记、扫描PDF分阶段缺口仍保留。本轮没有真实模型、活动API／浏览器业务、部署或H800验收。 原件／gold／模型／活动服务、DB、索引及535个build／web产物保持；本轮不commit／push／部署。完整凭据 `.local/oer-source-scope-quality-20261018-I38/verification.json`；同一本HTML追加 **I38**，I00–I37历史字节保持。
<!-- oer-source-scope-quality-I38-20261018:end -->

<!-- vetting-word-closure-I37-20261018:start -->
**2026-10-18 I37 最新状态：普通 Word 的原文观察、脚注引用、来源范围及 normal 消费接缝已修复并精确采纳源码。** 下方 I36 及更早状态为历史；本轮源码未部署到活动服务。

PRE 两处手工30分别保留到下一31之前的完整来源序列；原 XML 和同源旧页图共同核验，跨样式只按相同原生声明或完整 literal 来源序列判断物理范围，不用缩进容差或文件白名单授法律层级。G302 显式括号 Guidance Notes 独立成组，正文与指导各自的1、2不再互相混入，指导结束后不继续吞入尾部。正文的明确原生脚注引用携完整目标与四修订通道，effective/original/deleted/strike 沿同一候选图保留；删除内容只留在命名观察通道。

完整 Word 范围改在 fresh frame 内按真正选中的 chunk 派生，并绑定 canonicalChunkId、selectedPartsSha256；批量指针不预复制整章。修复每个 normal 指针递归扫描整份文档判断格式的重复工作，保留入口 seal、来源、CAS 和前后校验及全局深层异常检测。实际 PRE 的10,930个源单元（10,778个可检索指针，152个非检索单元）全部回放完成，修复前600秒超时与后续定位中止记录保留，不把失败算通过。

最终固定27份Word重新解析，墙钟15.953秒、解析器合计15.301秒；修前为已验证同源码/runtime的I36完整输出。34,943个原生成员、15,611个block及全部非范围字段的原值/顺序保持，4,864个旧范围ID及相对顺序保持，删除0；12个新增范围、21个已有范围变化均逐原XML审核，这不是缺陷数或模型准确率。22 PARSED＋5 PARTIAL保持。空原生标题后的截断范围被明确标为partial；PRE真实分节到更高非空标题的已证边界保住。

来源区间的实际改善为15个旧partial范围收口、10个新增完整范围；另6个旧完整范围只改判断依据，2个新增范围明确保留partial，不能当作新增漏读或语义评分。两脚注原本目标文字已保存，本轮补的是正文引用所需上下文的继续传递。最终离线Java前段43.954秒、Python完整CAS/registry封装读回290.157秒、Java sealed材料回放74.281秒；PRE指针primitive构建/序列化前段0.860秒，均不是活动API或模型耗时，未测JVM峰值。

真实955,161,123-byte PRE封装曾在64GiB堆下触发JDK整串UTF8编码整数溢出。共享编码从已有8KiB encoder抽取：计数用long、SHA分段处理，HTTP真正需要正文数组时按精确大小分配；canonical字符串先计算精确容量再拼接，保留原键排序、数字token和转义。4个超过7.15亿字符的压力用例、6个编码/canonical小测试及原有归一化契约通过。最终仍消费同一完整封装原字节，不改变1GiB/16MiB契约、不跳过seal。原消费失败和最初压力夹具构造失败均保留。

最终全后端3484项＝3369通过＋115条件跳过，0失败/错误；定向123项全过，与全量重叠不相加。跳过逐用例列入测试清单。真实PRE/G302完整Java→Python normal生产器→本地CAS/registry→Java材料及compact回放通过，共7个来源种子；不是mock、模型语义评分或活动服务验收。全程OCR/真实模型调用0。

play-equipment warranty 的第3条仍须组合空标题之后的(d)、期限表及共同尾句；G304第2条的后继缩进不相同，完整分界继续保留未知。原文均已保全，这两个局部范围不能用于自动整条采用。既有7个模板标记的含义、项目适用性和扫描PDF分阶段验证继续保留。

完整凭据 `.local/vetting-word-closure-20261018/verification.json`、`source-review/normal27-comparison03.json`、`source-review/independent-source-gate03.json`、`actual-replay/produce-final06`、`actual-replay/python-final04-guarded`、`actual-replay/consume-final07`、`adoption-result.json`。仅追加同一本HTML的 **I37**；I00–I36历史原字节保持。原件/gold/模型/活动JAR、服务、DB、索引及535个main build/web文件保持；本轮未commit/push/部署。
<!-- vetting-word-closure-I37-20261018:end -->

<!-- drafting-template-seams-r17-20261018:start -->
**2026-10-18 I36 最新状态：模板解析与 Drafting 消费接缝已修复并精确采纳源码，规则为 `native-template-rules-20261018-r17`。** 下方 r16/I35 及更早状态保留历史语境；活动服务尚未部署此轮源码。

SCT1/SCT3 的四个完整选择分支现携原生共同指导，12 个标记取得缺失的指导/条件关联；SCT6(3)(c) 的整项条件与局部 `#` 条件保为两层独立关系，不压成一个布尔值或扩大修改范围。SCC 原生 PDF p54 完整修订边注组中仅日期行与指导重叠的情况已补齐，恢复指导 capture/syntax 和精确 glyph 来源，保留三条边注；目标 scope 仍不因 capture 恢复而自动变完整，PDF 总体 PARTIAL 保持。

Drafting 沿同一 OER 原观察读取条件、来源关系和关联指导；完整指导以 `sourceObservationBinding` 绑定原观察、全文、范围、原 SHA 及三个分析身份，明确 `editableAuthority=false`，编辑目标另要求精确 `nativeBinding`。Bill 插入使用显式 `insert` 和一个零长度 UTF-16 原生点，多段替换要求明确 `replacementPlacement.spanIndex`；保存、确认、计划、编译和人工 override 统一校验。修复共享 Word 文本遍历误读属性 tabs 为可见空格、真实 run tab 被压成空格的根因，真实 SCT 的14个插入点均可准确绑定；未推断未来 Bill 条数/内容或采用项目值。

界面显示真实证据代次与状态；缺失/旧证据进入既有替换重传再审核步骤。生成只校验当前 confirmed graph 实际 selectedDocuments 版次，未选辅助 PDF 不阻挡 Word，PDF-only 提前说明需要对应 DOCX。多段候选仅在原范围完整、native spans/身份未改且用户明确选择动作/落点时解除待重绑。

验收：27份原Word修前/修后均实际正常解析、原件SHA保持；34,943原生成员及15,611 block身份/顺序/来源保持，变化按原XML与全部19,694 carrier ranges逐项核验，无宽泛trim或忽略正文。三模板完整保存观察复算保3,999成员、97指导、122条件、157标记、717组原范围和7个未知标记；SCT只补指定关联。SCC PDF完整保存观察复算保3,182成员、其他17指导/203组及全部61标记，p54来源进入Drafting阅读与named observation绑定且canEdit=false。四来源复算没有新PDF解析、OCR或模型调用。

最终较宽130套件 1407 项＝1303通过＋104条件跳过，0失败/错误；当前最终源码的真实三Word阅读和SCT14点保存确认/人工测试值/生成另行2项通过，与定向重叠不相加。前端198项全过、typecheck通过。原RED、早期消费失败、完整原件扩展回归超时和PDF helper绕过JSON wire造成的失败均保留；最终报告明确每个条件跳过与后续同用例实跑状态，不用超时或跳过计成功。

本轮精确采纳27代码/测试路径，随后仅同步这六份文档；其余baseline及535受保护main build/web产物保持。不编译main、不commit/push/部署，不操作活动服务/DB/索引。7个未知标记、未来Bill基数/项目事实及PQS适用性、扫描NTT旧缺陷/SCT40未执行页继续保留。完整凭据 `.local/drafting-template-seams-20261018/verification.json`、`source-preservation-review.json`、`word27-source-review/independent-source-gate01.json`、`adoption-result.json`；单本HTML追加 **I36**。
<!-- drafting-template-seams-r17-20261018:end -->

<!-- drafting-template-stability-r16-20261018:start -->
**2026-10-18 I35：Drafting 样板路由稳定性与 SCC 原生 PDF 具名范围已修复并采纳源码，规则为 `native-template-rules-20261018-r16`。** Word 优先后，独立 PDF 的原件及已经取得的完整解析结果仍保为未选择辅助源，不再误报同字节重复或丢弃；同 SHA 辅助记录可以补充观察，不新增原件副本。自动模板来源清单和指导读取共用既有未采用来源过滤，防止辅助 PDF 自动进入主图或补解析后误使草稿过期；全量来源列表和显式阅读仍可查它。

根与实施代理亲看 SCC 物理18／19页：显式 `# - The Roofing Installation...` 首项及两个跨行出现已补齐，新增1个组、8个逻辑出现／10个精确物理范围／8个 marker 范围；原203组按ID整值、相对顺序保持。三Word完整同源复算只变规则代次及两个摘要，原生成员、97指导、157标记、717现有组等整值及顺序保持。来源范围完整不授项目适用性或自动编辑。

最终定向218项全过，含真实三Word的隔离上传／读取和三family原生合成Word／PDF批量保存；较宽129套件1383项＝1280通过＋103条件跳过、0失败／错误，与定向重叠不相加。RED及测试运行中追加断言的原记录均保留；四完整保存输入修前／修后复算不叫新PDF解析或新OCR。精确采纳7路径（3产品＋4测试），main build／web产物保持，无活动服务／DB／索引／部署或真实OCR／模型操作。

旧r15仍保历史，作为当前r16分析使用时须显式重分析，不做GET自动重跑；历史已错误包含辅助源的图不自动迁移。SCT12处共同选择指导关联与另2处分层条件、7个Word未知marker、SCC p54 lane、扫描NTT旧缺陷／SCT40页未执行均继续保留。完整证据 `.local/drafting-template-stability-20261018/verification.json`、`source-independent-review.json`、`final-independent-gate.json`；同一本HTML追加I35。
<!-- drafting-template-stability-r16-20261018:end -->

<!-- oer-module-seams-20261018:start -->
**2026-10-18 跨模块数据流／变量接缝修复已采纳源码：** 沿现有 OER 原件身份→原生观察／coverage→SourceDocument→ordinary／canonical→Drafting、Vetting、Advisory 链检查，七类可复现问题已修。Drafting 源绑定现在同时比较既有 analysisInputSha256、analysisSha256、evidenceStatus，原件／正文／算法版本相同也不能掩盖证据代次变化；预览显示、effective 与 actions 使用同一规范化提案且不落库；fixed／system／derived 字面值在保存／确认前按完整 children schema 校验；业务明细 id 明确可见并与 _itemId 行身份分离，legacy 隐藏规则保持。

Python 四 native registry 的完整父对象由弱对象等值改为既有严格 JSON 序列化比较，false／0、true／1 分离；实际隔离 ASGI 原错误输入已由200变422且编码／预测／项目持久化前拒绝。Vetting 的语义引用和 rule canonical 绑定不再把 Unicode 空白当空 needle 误定位；Advisory 必需正文／actor／期限起点拒绝 Unicode 纯空白，原文／prompt／POLICY_SHA不改。来源、候选、人工采用、未知与法律适用性仍分别判门，不创建平行解析器或变量真源。

最终隔离后端 329 套件／3404 项＝3289 通过＋115 条件跳过，0失败／错误，明确为完整一轮加环境修正后仅原失败套件的同用例复核合并。原1个报告输出目录未配置错误保留，源码／测试未为环境修正修改；Python定向40全过；前端194全过与typecheck通过，重叠运行不相加。20代码／测试路径精确采纳，14产品＋6测试；采纳时其余1696 baseline文件及535 main build／web产物保持，随后仅授权同步三文档。原RED和环境／helper失败保留。无main编译、真实OCR／模型、活动服务／DB／索引、部署或H800操作；旧来源质量unknown／PARTIAL和大输入容量边界不升级。

完整凭据 `.local/oer-module-seams-20261018/verification.json`、`adoption-result.json`、`module-broad-combined04-summary.json`、`registry-parent-json-independent01.json`、`drafting-seams-independent-review02.json`；同一本本地HTML继续I34。本轮只确认所查契约与修复路径，不宣称所有跨模块情景或真实业务质量均已验收。
<!-- oer-module-seams-20261018:end -->

<!-- oer-native-pdf-group-closure-20261018:start -->
**2026-10-18 最新收口：Word 完整章节／条款范围阶段已完成，原生 PDF 的已审完整来源组与消费接缝也已修复并精确采纳源码。** 沿同一 OER 原生观察→candidate graph→selected→ordinary／canonical→model／compact 链，不另造解析器或 canonical 真源。GCT 保条款完整尾段、准确 Clause2b→2(b) 边注；GCC 4.2 保跨物理19／20页21行及六小项，到实际4.3排他停止，109个多候选字面引用仍 unknown；COM11 p15普通正文命中取得独立 network／stream 原组及准确 Notes，method／frame／glyph namespace／CAS 不合并，不自动选方法。

SCC 原生 PDF 修复了 Word 缩进规则误用于 PDF、(c)续行误切共享尾段、跨页页眉页脚混入正文，以及“最后一句”跨物理行漏掉前行星号。九个明确目标、两组共同尾部及 p62 两个 UTF-16 区间 [32,81)／[0,51) 均逐源核验；3182 named-channel成员、18指导、21边注、61marker保全。原202组中199整值保持，恰3组更新、1末句组新增、0删除；两个新增具名词组范围及#亦独审通过。p54指导lane缺完整框架继续 unknown；p18:27 Roofing Installation 的 secondary named-literal／条件边仍 unknown，原文、共同context、指导和marker完整保留。完整物理来源范围不授法律适用性或自动编辑。

最终采纳7 main Java＋4 test Java共11路径；前一阶段Word12路径和既有Drafting改动保留。SCC115项定向全过；133套件1489项的同用例ID两轮合并为1373通过／116条件跳过、0失败／错误。原172环境错误完整保留：170为本机JDK AF_UNIX Selector前置、2为未设置的精确离线夹具；仅测试进程的临时目录和只读夹具环境修正后重跑原9套件，未改产品／测试换绿。新增5个offline producer条件跳过不记通过。三Word完整旧模板evidence逐值保持；GCT／GCC／COM11最终完整graph字节及所有selected／ordinary对象与已独审06完全一致；Python manifest／CAS→Java pointer→model正文／context／关系／unknown→ordered compact三来源回放通过。COM11空文本method候选仍在完整manifest及正文context，不生成独立可检索引文。SCC真实Drafting reading六类证据字段完整保留，canEdit=false。

容量门独立：SCC同一完整保存输入8GiB在指纹物化OOM已保留，单JVM32GiB／300秒上限回放92.891秒通过；PRE此前同类32GiB边界仍在Word阶段凭据。未授当前服务容量或整份PDF准确率。PDF仍 PARTIAL，扫描NTT12页原缺陷／SCT40页未执行、Word337歧义＋256部分范围、7marker／14较广条件边／Bill最终基数与项目适用性均保持。真实OCR／模型0、无活动服务／生产DB／索引／部署或main编译；892 main build／web、343 tools保持；精确采纳时830非目标baseline文件保持，授权同步规则与handoff后其余828保持，仅这2份入口文档更新，逐SHA详见独立读回。

完整凭据 `.local/oer-word-pdf-closure-20261017/pdf-stage-verification.json`、`pdf-preparation/pdf-post-adoption-independent07.json`、`pdf-broad-final-combined09-summary.json`、`scc-source-independent01/scc-actual10-source-comparison01.json`，同一本本地HTML追加 **I33**。来源、代码／契约、离线消费、容量、活动API／浏览器／模型／业务／H800分别判门；旧阶段“PDF未修改／未完成”按历史时点阅读。
<!-- oer-native-pdf-group-closure-20261018:end -->

<!-- oer-word-source-range-closure-20261017:start -->
**2026-10-17 当前执行顺序：Word 完整章节／条款范围已完成来源及消费核验并精确采纳源码，接着修原生 PDF 完整来源组关系。** 沿现有 OER 原生观察和 canonical candidate 链补齐来源样式／编号布局证据、NTT 跨格／续段、SCT 跨表／原生编号、SCC 点号父子范围、PRE 原生章节与手工编号物理区间；不以样式名或缩进猜法律层级。TOC 复用同次已有字段角色且须覆盖整段有效文字；长表行切片使用同源、唯一全文、UTF-16、parent SHA 和段序核实的 paragraph→carrier 范围；最后条款只在实际 loaded story 根存在且精确绑定时闭合。指导、页脚、并行栏、原生编号来源及 unknown 分别保留，不另造解析器或自动采用项目值。

已采纳 7 main Java＋5 test Java，共12路径；先前 Drafting 15路径改动保留。165项定向全过；较宽96套件1023项＝924通过＋99既有／条件跳过、0失败／错误，二者重叠不相加。27份实际 Word 全部正常返回且仅剥3类新增元数据后，完整旧 `parsedDocument` 与 I29逐值一致；独审34943原生段成员、4864范围（4271来源完整、337歧义、256部分未知）、19694精准carrier范围／14899 carrier和282真实story根。范围数量不是整体业务准确率；15249成员未获精准carrier子区间仍保原文，不计识字失败。标准／项目六份NTT/SCT/SCC及PRE两种子均经实际graph→selected→ordinary/model→compact校验；项目NTT长行原失败种子已闭合，PRE手工6保32段、空段和30个a…dd编号，到7排他停止。

PRE全图物化8GiB堆失败已保留；同完整保存输入的32GiB、单JVM、300秒上限隔离回放44.956秒通过，运行期观察工作集21.1GiB（非峰值），不授当前服务容量验收。27原件、822其他baseline源文件、343工具文件和892 main build／web产物保持。无main编译、commit／部署、活动服务／DB／索引操作，OCR／真实模型0；未授浏览器、项目适用性、自动编辑或扫描版验收。完整凭据 `.local/oer-word-pdf-closure-20261017/word-stage-verification.json`、`source-review/word-actual27-independent-gate04.json`，继续单本HTML **I32**。PDF产品此刻尚未修改：GCT缺正常来源句法组层，COM11已有独立method组但正文命中缺闭包；二者分层修，不将历史未采纳GCT候选当现有normal事实。
<!-- oer-word-source-range-closure-20261017:end -->

<!-- drafting-oer-consumer-seam-audit-20261017:start -->
**2026-10-17 Drafting 消费接缝核查及修复：** 当前三份 Word 的来源证据可支撑带来源阅读、人工确认规则、项目值明确采用及原件生成。已修完整范围/命名通道/无指导字段进入候选时的丢失、多段显示引文与实际绑定不一致，以及跨段替换缺少明确落点却显示可生成的问题；复用共享 OER 原生位置及既有编辑器，不另造解析器。真实三 Word 的当前隔离上传/读取/消费已补测；数量及最终回归见[人工审核接缝记录](specs/drafting-human-review-integration-20261017.md#2026-10-17-oer-consumer-seam-follow-up)。7 个未知 marker、14 处未完成条件边、Bill 零长度插入锚点与项目适用性继续待确认；PDF/扫描原质量边界保持。仅采纳实测源码及文档，未改活动服务/JAR/DB/索引，无真实 OCR/模型/浏览器运行或部署。
<!-- drafting-oer-consumer-seam-audit-20261017:end -->

<!-- drafting-template-acceptance-priority-confirmed-20261017 -->
**2026-10-17 用户已确认验收顺序：先收口 Word 与原生 PDF 的解析质量，扫描 PDF 分阶段验证。** 当前验收不要求同步跑完 NTT/SCT 共52页扫描；已完成的NTT12页真实结果及缺陷保留，SCT40页尚未启动。每阶段分别记录实际覆盖、源质量、耗时及未完成，不以Word通过替代扫描版通过，也不由本次确认自动新增OCR、Goal或定时任务。

<!-- drafting-template-router-source-adopted-20261017:start -->
**2026-10-17 当前状态：NTT/SCT/SCC 模板专用解析 r15 已精确采纳到主源码。** Word 优先、实际字节分格式和 family/版次隔离；复用已有 OER 原生遍历，保 Guidance、完整范围、条件原文及命名通道位置。三 Word 冻结97组指导、157标记、3999原生段对应；全部63个已声明完整语义范围源核通过，新增27无局部标记填写区及1个Mr/Ms候选也逐源核验。14个Bill描述只给插入锚点，未来长度/列表基数和项目值未知；7个Word marker继续unknown，14处较广指导的直接条件依赖边未完成，原文上下文保留，不授自动编辑或完整项目条件图。

最终521项＝487通过＋34既有/条件跳过，另真实三Word隔离upload/reading/evidence方法1项通过；27普通Word全parsedDocument与I29保持，三模板去仅两可选coverage域后整值保持。SCC独立PDF18指导正文及边注分开保留，但normal仍PARTIAL。NTT12页真实OCR已完成并揭示主候选漏星/公式/补括号缺陷；r15对完整保存结果仅复算证据，0新OCR且不选未验证候选，不授模型质量提高；SCT40页未跑。活动API/浏览器/真实Wordpreview/业务验收未授通过。

13Java＋1Vue精确采纳，完整810后端文件等实测shadow；其他797、Python293、main target811（活动453）保持。无commit/push/部署、服务/DB/索引操作，不创建Goal/提醒；无模型部署或写操作，未执行权重逐文件before/after核验。当前说明见[模板专用路由实施文档](specs/drafting-template-source-routing-20261016.md)，本地完整凭据在`.local/drafting-template-routing-20261016`，继续一本HTML的I30。旧“实施中/未采纳”段落按历史状态阅读。
<!-- drafting-template-router-source-adopted-20261017:end -->

<!-- drafting-template-router-authorized-20261016:start -->
**2026-10-16 最新直接授权：为 Drafting 的 NTT、SCT、SCC 标准模板实现专用路由及来源证据组装。** 用户要求兼容 DOCX/PDF，优先 Word；根代理须亲看本版源 XML 和难页，逐模板确定 guidance notes、星号／井号、条件及完整修改成员，包含跨段／跨表／跨页和句内局部范围。此授权覆盖下文“不扩展 Drafting 讨论”的旧轮次限制，但不授权改变活动服务／DB／索引、训练模型或自动采用／编辑模板。

专用入口复用共享 OER 的实际格式解析；Word 正文、编号与锚点以原生 OOXML 为主，页面辅助解决排版歧义。按实际原件 SHA、story、part、node path、文字通道及代次绑定；模板／项目成稿以及 Word／PDF 不同版分别保存，不因文件名或日期相同合版。marker 先是待处置候选，不能直接当变量或删除命令；guidance 原文、捕获完整、原文语法闭合、目标范围完整和适用性分别报告。未知或冲突不得供自动删改。Word 优先不等于未读 PDF 与 Word 同版。

隔离实现及源审证据位于 `.local/drafting-template-routing-20261016`，继续同一本 OER HTML 台账。当前实施中，独立参考、代码／契约、真实解析／OCR、完整目标成员和业务／编辑验收分别判门；不得以候选数量或代码通过宣称全模板范围已验收。本轮不创建 Goal 或提醒。
<!-- drafting-template-router-authorized-20261016:end -->

<!-- oer-i28-i29-resumed-closure-20261016:start -->
**当前源码状态：I28.1、I29 两批修复均已精确采纳，采纳后独立复核 0 Must。** 此段为最新直接修复状态；下方停止、候选与旧 Goal 状态保留历史语境。本轮 Goal 工具实查 null，不创建新 Goal 或提醒。完整范围仍为48来源位置／39解析原件／217逻辑输入，本轮实际验证27份Word；不扩展Drafting业务讨论。

**I28.1：Word共性格式、字段、兼容分支与normal容量已收口。** 25个源码／测试文件精确采纳，完整1525个源码／资源／pom／Python文件等实测shadow，其他1500文件与453活动产物保持。5608个唯一格式片段、924个唯一字段均源绑定；4组非空兼容文字不再双份进入正文。实际332项Java＝326通过＋6既有跳过；本次受影响Python46项通过。完整27份保存结果的2629个切块经graph／ordinary／compact真实还原和非作者核验通过，15659个WordCell整对象保持，22个partial表行仍可取得完整单元格及注释。材料owner156.875秒、峰值31215980544字节；不是纯parse或模型耗时。此前异常JSON根类型guard疑点已撤销：原严格JSON入口已保护，不新增重复产品守卫。两次验证器误判失败保留，最终完整JSON结构及整份wire有序字节／SHA门均通过。

**I29：所属标题和结束边界文字已真实传入局部材料。** 3个产品文件＋1个既有测试精确采纳，完整805个源码／资源／pom等实测I29shadow，其他801保持；720个Python文件独立保持I28采纳后状态，453活动产物保持。复用同一次段落解析的四文字通道，1187个原生标题与967个下一标题边界逐原XML源核通过；220个container_end不展开整文。去掉仅两类新增heading字段后，27份完整parsedDocument与I28逐值相同。实际选中1183个唯一heading／5768个引用完整传入材料；差4个均为空且无retainedBlockIds的源标题，normal／graph仍保留，不能将此比值当准确率。PRE缩写表89行保持，真实尾行切块携heading103的ABBREVIATIONS与原p2324的SPECIFICATION；B9续段也携原生所属标题及下一标题文字。原生层级、成员与结束位置未重写，单元格和文本框使用精确段落，不以整行替代标题。

**实际验证与成本：** I29最终341项＝335通过＋6既有跳过，由原328项和修正fixture后新执行13项合并，明确为两次调用；首轮1 failure／6 errors保留，三个产品文件未为测试改动。27原件各正常parse一次，合计7.8608132秒，连保存9.9197415秒；随后全27材料owner141.406秒、峰值31153381376字节，完整wire还原及标题／成员／来源独审通过，进程均释放。普通材料raw982931082字节、wire raw157382261字节；这不是prompt/token统计，也不是速度收益对照。新增candidateStructure标题元数据会使相关真实内容指纹更新，不宣称跨代指纹相同，不改历史结果。

**仍需继续的质量线：** PRE被拆分普通段body:3469:paragraph的格式映射继续明确partial_unknown_scope。B9手写6.与原生a…dd同用CLAUSE-2且后者均ilvl0，不能据样式名或编号级授业务父子；独立源查已定位direct paragraph／style／numbering三层ind、tabs、jc证据尚未序列化，原始twip与字符单位及覆盖差异不能混算。下一小步先在共享原生段落观察路径保这三层来源声明，再复用可靠docx_rendition文字坐标辅助核歧义，仍有需要才走既有局部OCR布局路线。SCT无原生纲要、NTT跨单元格及实际分页／完整业务章节树不由本轮升级通过。GCT／GCC无本轮新的PDF验收或模型业务分数。

**执行边界与入口：** 全程真实OCR／模型调用0；11个PS示例仅保位置、上下文和原始对象／预览资产连接。原件／gold／固定成果及模型保持；活动服务／JAR／DB／索引／部署未改。成果只维护同一本本地HTML：`.local/oer-recognition-evolution-20261015/logs/index.html`，当前I28.1及I29；实际证据分别位于本地I28、I29的source-adoption01及independent材料报告。
<!-- oer-i28-i29-resumed-closure-20261016:end -->

<!-- oer-docx-native-first-20261016:start -->
**2026-10-16 最新直接指示：Word 以原生 OOXML 为主。** DOCX 沿现有专用解析分支，逐份读取实际文本、包关系、styles/basedOn/outlineLvl、numbering/lvlText/start/override/restart、字段、修订、表格及故事部件；用户自定义规则按本份原件解析，不由统一文件名、样式名或固定编号假设代替。派生 PDF／OCR 仅辅助原生 XML 与文本无法确定的视觉排版，不作为 Word 正文或编号的主来源。此前 DOCX 双视觉实验保留为历史证据，不能据其将当前 Word 主路反转。清查并修复人为缩小支持范围的代码门，合法 OOXML 规则应实现；损坏、循环、溢出、来源绑定及防静默丢内容的检查保留，原件缺证逐项明确。I25 优先补原生编号与文档实际规则，保留 I23 冻结候选、输出和未执行评分，不借本轮修改历史结果。完整 27 Word 及原 48/39/217 范围保持；原件/gold/固定成果、模型及活动服务/DB/索引边界保持。


**I25实际闭合并已采纳13文件：** 27份Word各正常直接解析一次，OCR/模型0；282项回归＝276通过＋6既有可选跳过。原XML独立逐项核验1187原生标题、24个outlineLvl9取消项及PRE长表186成员路径全部对应；旧15606块、表格与分节保持，40个精确文字字段变化仅为PRE13编号及6符号，PRE整篇按完整源序重建也exact。PRE487/487编号已解；保险文件从PARTIAL变PARSED，整体20 PARSED/7 PARTIAL。13候选源码逐pin采纳，当前全部src/资源/pom逐字节等同实测shadow，453活动产物保持。新producer为direct parse，旧保存结果带observe+identity，69路由身份字段差异完整保留，不授全路由metadata旧正确或完整语义通过。corpus12另19个Wingdings编号后由下述I25.1闭合；I23/I24原未完成门与失败保持。27个parse调用合计6.5039秒，producer连保存8.4342秒，owner10.516秒，含义不混用。当前Goal工具实查blocked，当前直接用户修复有授权，不记active或complete；单本HTML已追加I25。

**I25.1字体编号已修复并采纳，采纳后独审0 Must：** Marking Scheme（corpus12）19个原Wingdings F06C编号按原字体和Unicode一手映射恢复为U+26AB；该文件220/239→239/239。原19项字体/码位/num/abstract/level/计数逐XML对应，其余220项编号完整对象保持。事前冻结的4个源块/20个完整文字字段及整篇aggregate精确；按明确变化重建整个旧parsedDocument后与实际整值相等、额外差异0；旧78块、nativeOutline/sections/tables均保持。实际136＝132通过＋4旧可选跳过，9新反例方法全过；主题字体优先级初稿缺陷保留，最终未知主题/冲突字体/未知码不猜，多字符/空格正常。单原件parse1.8147秒、连保存2.0954秒、owner3.906秒；OCR/模型0。4main＋1test精确采纳，完整当前src/resources/pom与实测版本逐字节相等，453活动产物保持；未重跑全27/282。该文件18个既有结构警告、PARTIAL状态保持；完整语义/分页/业务及I23/I24原缺口不升级。单本HTML追加I25.1，本轮已收口；Goal工具仍blocked，未记complete。

**I26／I26.1已闭合并合并精确采纳：** 共享DOCX原生路径恢复标准SCC4／项目SCC3共7个OMML公式，133文字节点／7分式／42下标逐XML对应；另25份完整normal保持。随后补齐PRE等3Word共6个脚注引用绑定，2空note正常绑定、3自定义标记原样；完整27仅6个既存owner新增引用对象，全部旧正文、7公式、892编号、纲要／表格／分节保持。最终307＝301通过＋6既有可选跳过；5份完整来源经graph／ordinary／compact解码逐对象与文字核验通过。2main＋6test共8路径一次采纳，完整801源码／资源／pom逐字节等于实测note-shadow，453活动产物保持，采纳后不同作者复核通过。两次27原件parse分别6.4120／6.7292秒，后者连保存8.5017秒；材料成本另记台账，不混算解析耗时。0OCR／模型，原失败保留，不授整体合同语义／分页／PDF／图内文字或新模型评分；I23／I24原缺口保持。当前Goal工具无目标，不冒充active／complete；本轮直接修复已完成，活动服务／DB／索引／部署保持。
**I27只读内容验收已完成：** 全27 DOCX的15606块与源位置可解，72965物理文字atom按顺序保留在originalText，未覆盖原生story文字0、U+FFFD替代字符/非法控制0；这不是唯一可见文字或准确率。7公式/6脚注重新核源仍对应。已证共性缺口：两Marking Scheme的4非空AC逻辑组双份进入有效正文；PRE普通run上下标及6附件用于说明/待填内容的行内斜体范围未传递；PRE11个PS对象/22对象与预览关系保持，但内部内容未展开。当前可作带来源的文字读取/引文与局部辅助输入，不授全量自动业务验收。当前标准SCC/PRE graph分别17754107/158130160字节，超过显式prepare16777216字节门；普通upload不经此门，未调用API，不泛称模块全被挡。下一步先补共享OOXML格式证据与兼容分支，再按对象关联局部补读；无本轮产品修改/新parse/Java/OCR/模型/服务/DB/索引变化，原件及实际结果保持。详见单本HTML的I27和本地I27/content-module-input-acceptance01.json。

**I28 最新示例附件口径：** 用户已确认本次 PRE 的 11 个 Photoshop 嵌入图均为示例附件，只需保留原始对象/预览资产连接、来源位置、所属章节与前后文，供前端按需调取查看；不将其内部文字或表格列为本轮识别质量缺口，不扩展或调用对象 OCR。此前原件内部内容调查和页码定位保留为历史证据，尚未执行的 OCR 计划取消；Word 正文的原生格式、字段/目录、兼容分支与容量修复继续。章节层级须逐份区分真实 outline/style/numPr 证据与纯手工文字/缩进，不能按外观授原生语义。

**I28 章节结构验收补充：** 已核实原生标题层级与作者手敲章节号可以同时存在；不能把 OOXML 可读、原生 outline/编号存在或文本保全等同于完整业务章节树正确。逐份保留 outline/style/numPr 与表格/缩进/文字编号的证据；SCT 等缺少原生层级、NTT 跨单元格等存在歧义的部分，必须经渲染页面布局辅助核验。可先复用派生 PDF 的可靠文字坐标；仍需视觉时沿现有 OCR 布局路线局部核验，正文文字与编号继续以原生 XML 为主。层级缺证/冲突须显式未知，不由格式修复或目录角色恢复授予完整章节树通过；本轮没有执行新的布局检测/OCR。

**I28 用户已叫停：** 隔离候选已完成332项Java（326通过/6既有跳过）、44项受影响Python及完整27原件源核；当前未合并主源码，最终完整材料验证未执行，共享容量另有异常JSON类型guard次序的开放审查项。停止继续实现/实验，不启动新Goal或模型，完整证据和停止状态见同本HTML的I28与本地I28/user-stop-receipt01.json。此前本轮格式/目录等通过仅授候选，不授完整章节树、活动系统或业务通过。

**I28 用户最新恢复修复：** 用户在停止汇报后明确要求“行，修起来”，继续先收口未采纳候选：补测共享容量边界、完成27份保存结果的材料传递验证和独立复核，再精确采纳。恢复后已核清此前异常JSON类型guard审查项为误报，原严格JSON入口已拒非object根，tiny补测通过，无需新增产品守卫；随后按实际原页与布局证据处理PRE章节/长表范围和分页接缝。此前停止回执保留为历史；本轮不新建Goal或定时提醒。11个PS示例仅保位置/上下文/原始资产连接，Word原生为主、布局辅助、冻结模型和活动服务/DB/索引/部署边界保持。
<!-- oer-docx-native-first-20261016:end -->

<!-- oer-focused-native-routing-20261016:start -->
**2026-10-16 最新直接授权：继续原OER能力修复，质量重点为PRE、NTT、SCT、SCC、GCT、GCC。** 忽略Drafting样板解析引擎讨论，沿原共享OER路径和ENG/EAC门继续。本次创建前Goal工具实查null，旧active回执保留为历史；已先保存本次六类重点目标，随后Goal工具实际返回active；准确回执已存goal-resume-03/actual-goal-created.json。不重做I00-I20；I20原实际结果独审、四文件精确采纳、fresh编译和采纳后独审已闭合，0 Must；I21分节与页眉页脚绑定已精确采纳并完成采纳后独审，继续I23正文层级、完整成员与跨页边界质量线。核Word原生分节、headerReference/footerReference、default/first/even、首页/奇偶页开关及继承，保正文、表格、空结构、页眉页脚、脚尾注、公式/对象和PDF文字/表格/控件的来源及unknown；按身份/版次/实际结构分路，不由路径、编号或邻接授条款范围。原完整分母、旧正确和跨文件质量门保持，项目PRE在范围内、标准/项目和Word/PDF版本隔离。保原件/gold/固定成果及冻结模型，不改活动服务/DB/索引/部署，不恢复08:30提醒或新增timer。本次目标与实际状态入口为本地goal-resume-03，单本HTML保持。
<!-- oer-focused-native-routing-20261016:end -->

<!-- oer-i21-current-progress:start -->
**I21已闭合并采纳，采纳后独审0 Must：** 正常Word解析保留原生分节、页眉页脚引用、六种类型槽、原始开关及继承候选。完整27份原件各正常解析一次、各两次材料构建，与独立原XML配置及全部旧内容对照通过：144个既有分节、864槽＝152显式目标＋143有目标继承候选＋569无目标；569不是空白页或坏值。2630个切块及旧正文、表格、位置守恒。实际回归249总数＝243通过＋6既有可选跳过，0失败／错误；19 PARSED／8 PARTIAL保持。实际评价05用184.344秒、峰值Job提交6062747648字节，独审0 Must；三次原失败及首次释放观察缺口保留，不追改历史。

两main＋一既有test已精确采纳。root亲收原工具session9661／a8c85b→1cded7／exit0；采纳40.235秒，其中fresh隔离编译28.610秒，639主类＋42资源逐字节等于实测runtime，峰值Job提交2418470912字节，准确进程释放。791其他源码、453活动产物保持，采纳后不同作者实际复核0 Must。原正常执行旧保存回放101.594秒、新解析及两次材料364.968秒、总472.375秒保持；这些不同phase／核验时间不混作纯解析耗时。普通材料保存未压缩JSON由156906407增至257474116字节（+64.0941%），不等于wire／prompt／token成本。实际分页、完整条款语义、业务／H800未由本轮通过。

**I22成本对照已闭合，不采纳：** 完整同一saved27两runtime串行各一次，81组完整JSON及真实指纹均保持；baseline174.391秒／峰值20015263744字节，candidate178.547秒／26049740800字节。没有测得收益，不继续围着一行反复测，也不由单次结果推断稳定回退或分配因果；独审0 Must。I21采纳不含该Graph一行。

本项继续原39解析原件／217逻辑输入，重点PRE、NTT、SCT、SCC、GCT、GCC，忽略独立Drafting样板引擎讨论。下一质量线为母项与完整子项、条件／Notes／侧注及跨页终止边界。PRE13条未解编号已由旧／新完整记录逐项确认为超过z的同一既有formatter边界；root另亲看既有派生完整69–71与542–544页，后续先核一手规范、原生语言和适用条件，不按文件名／固定页码调规则。完整语义仍unknown。单本HTML继续维护；Goal active，模型／配方冻结、活动服务／DB／索引保持，提醒继续PAUSED。
<!-- oer-i21-current-progress:end -->

<!-- oer-i23-candidate-progress:start -->
**I23候选02实际编译与回归已通过，尚未采纳。** 候选01母子范围交叉Must保留；修订02约束祖先停止点并检查完整子范围。实际272＝266通过＋6既有可选跳过，0失败/错误；12个新增方法及11个Standalone边界用例通过，旧249项身份/状态保持，不同作者实际复核PASS/0 Must。完整27Word＋5PDF的同normal两代重放现均结束：各32来源、3037切块及3037普通材料；基线274.969秒/峰值31805718528字节，候选355.187秒/34453499904字节。root分别亲收原工具32570→9a52f7及2509→f279ec、exit0并准确释放。基线最小实际独审PASS；候选实际及评分器05独审继续，六类质量分数仍null。上述时间包含capture、材料、快照及写盘，不是原件解析或模型耗时。0新原件parse/OCR/模型/HTTP；不能据返回成功宣称来源准确率或超过历史最好。FoT扫描control16原FAILED、9页全失败与空输出保留，不授解析成功或结构泛化通过。

**剩余质量重点：** PRE缩写表完整逻辑框架与13处超过z的旧编号；NTT同一表格内子项的完整多行范围；SCT Note3(a)(b)(c)与跨页表格引用及Note4停止；SCC17.301引用替换20.1的嵌套与SCC18终止；GCT旁注精确2(b)候选；GCC4.2跨页续项与4.3终止。旧字和物理容器存在不等于这些关系已验证。新逻辑库存仅沿ordinary候选通路，canonical选中材料尚未传递，完整条款语义保持unknown。root已亲看13张完整难页，保持跨文件反例与旧正确，不按单一文件答案调规则。

**PDF元数据调查纠正保持：** 原first-key扫描误取表格内部coverage的缺失判断已撤回；准确/parsedDocument/coverage/readingPlan/tasks证明GCT/GCC均有native_text_and_page_frame且sourceSha相符，不做相应route补丁。GCC保存normal实际raw1502122468字节，按真实成本规划，不改原输入。

**大文件容量链已定位，尚未修改。** 同源graph raw：标准SCC14885645→20536830字节、GCC9200732→19540858字节，候选新增跨过Java显式prepare的16777216字节图输入门；PRE130857206→187299416字节，两代均超门。Java/HTTP/Python/registry/validation共11处相关容量点须按normal来源一致处理。仅确认图与具体门关系，不能声称旧完整projection/HTTP此前通过或所有上传被挡；graph不是wire/prompt。Goal active，完整48来源位置/39原件/217逻辑输入、冻结模型、活动服务/DB/索引边界保持；单本HTML持续维护。
<!-- oer-i23-candidate-progress:end -->


<!-- drafting-compact-goal-20261016:start -->
**2026-10-16 Drafting 新直接授权：按独立审计建议建立对比实验并启动 Goal 迭代。** [有限对比实验](specs/drafting-compact-contract-comparison-20261016.md)已先保存，Goal 工具随后实际返回 active；回执在本地 I22-compact-roundtrip/goal-start-receipt.json。先做 compact→旧 typed 链的实际往返／反例求值、190 定义逐项能力账和正常 OER 来源接缝；适用离线门通过后，沿原总硬限64调用／2097152声明生成tokens（起点56，剩8次／262144）进行M2.7与准确M3.1对照及选中候选3次局部多题重复。完整图谱、来源质量、真实27B／H800和产品门不因局部通过而升级。其他聊天正常OER修复保持独立；不停止活动服务或新增timer，不自动push／PR。下方Goal null／讨论状态属于此前历史，旧失败保持；同一本Drafting HTML继续记账。
<!-- drafting-compact-goal-20261016:end -->

<!-- drafting-graph-discussion-only-20261016:start -->
**I20／I21有限试验已结束：** 用户追加M3.1同题；实际共6次：M2.7两次、M3一次、准确`MiniMax-M3.1-Flash-Preview`三次，全部终态。M3.1原JSON／四字段3/3；r2已有一份来源等价的局部可消费候选，r1用途变额外guard、r3用途descriptor与guard尚有歧义，不授重复稳定或全图通过。新型号强制adaptive、官方默认max，与M3关闭思考不同。完整字典SHA保持，190/190定义可映射八值型；9个PDF复杂schema、4个未定义来源ref及外部接口原缺口保留，不称全量结构／模型覆盖绿灯。证据进同本HTML，无新增调用，Goal仍null。
**I20最新有限授权：** 用户要求按减负逻辑试验，同时确保覆盖现有变量。保留完整V/P/R/I/C/F/D/A/E字典，缩小模型单次输出职责；对Word顶层／嵌套与PDF独立定义做覆盖审计。相同SCC原句、独立NTT示例，M2.7／M3先各一次，必要时各最多3次，逐次准入且沿原64调用／2097152声明生成硬限。Goal仍null，不恢复全图循环；记录语义、原样格式和可组装性，保原失败与未覆盖项。
**I19评分解释修正：** 下述各0/3是原完整结构验收口径，不能当成纯语义理解成功率。模型提示未规定适用域的独立表示与执行规则；M3末轮已在事实／动作中保留building域，将其直接视为来源语义丢失不严谨，应记“执行域约束未定义／未验证”。原始评分和失败不覆盖，解释已追加HTML；本次0新调用。
**I19已收口：** 六次同输入真实调用均终态；每模型原样严格JSON为2/3，完整来源语义各0/3，正确阈值／合取／权威缺证等局部保留。主要未决是适用域约束不完整及M2.7部分反向动作越界；M3末轮域式事实描述有改善，不强制独立boolean。独立源审和原始失败已进原HTML；不再准入新调用，Goal仍null。
**后续有限授权（I19）：** 用户要求先测“guidance notes＋其他条目的已拆解示例”能否仅靠语义正确还原。仅对 Word SCC 单句与独立 NTT 示例做 M2.7／M3 同输入小对照；先各一次，必要时原样独立重复，总计最多6次，沿用原硬预算与逐次准入。Goal保持null，不恢复完整图谱循环、定时任务、解析工程或活动系统变更。输入、原始响应与独立原文复核追加同一本本地台账。
**最新：用户已停止本聊天Goal，当前仅讨论第一步语义编排。** Goal工具返回无目标；本轮44个MiniMax任务均终态，Luna／Terra无准入、未执行。不得按下方历史active状态自动恢复实现、复核或模型调用；等待用户新的执行指示。本项不影响其他聊天的OER／解析任务或活动系统。
<!-- drafting-graph-discussion-only-20261016:end -->

<!-- drafting-graph-stability-campaign-20261016:start -->
**2026-10-16 最新授权：持续迭代变量图谱，Goal active。** 用户允许自主调整工作流（包括分文件抽取后综合合并），目标优先M2.7稳定产出正确图谱，必要时转M3同标准；每轮回看累计证据、控制中间错误传播、保原始失败并追加到同一人话HTML。文件分段不取消三模板同项目及跨文件关系的最终完整门。见[Goal／任务与验收](specs/drafting-graph-stability-campaign-20261016.md)，本地入口`.local/drafting-graph-stability-campaign-20261016/state.json`和`logs/index.html`。新活动与旧18调用独立；每轮≤8、首24审核、本阶段≤64／累计声明生成2097152、并发2、无自动重试。另按用户要求准备[模板解析开发交接](HANDOFF-drafting-template-evidence-parsing-20261016.md)：条目层级、精确原文、布局、完整跨页／跨文件影响范围及Word／PDF SCC隔离。用户另交agent实施解析，本聊天不自动改parser或活动系统；Bonsai不加载，原件／权重／gold／fixed05、服务／DB／索引和发布边界保持。正确全量图谱与冻结方案至少3次独立重复实际达标才complete，不因局部结构绿或耗尽预算完成。
<!-- drafting-graph-stability-campaign-20261016:end -->

**2026-10-16 追加授权：** 用户要求5.6 Luna／5.6 Terra各一次同题对照，调查任务编排的不稳定因素；准确型号、原证据与独立语义门保持。实际入口／运行环境差异和有限资源先登记，不自动重试、换型或提高既有硬限；单次控制不授稳定性或完整图谱通过，详见[活动spec](specs/drafting-graph-stability-campaign-20261016.md)。

<!-- drafting-guidance-followup-20261016:start -->
**收口：本轮18次调用全部返回，已停止新增。** A5、B基线5、紧凑对照4、M3局部METHOD1、M2.7紧凑局部METHOD3；回执齐、请求hash匹配、公共租约清空。紧凑输入M27结构1/2、M3 0/2；M3局部alias自比较placeholder失败，M27局部alias结构过后atomic两次均因V1布尔值域类型错误失败，review／recheck未执行。原失败与基线72项未观察保留，完整流程未过，不追加Bonsai。代码自检、结构及代表原文语义独立报告，详见[收口记录](testing/drafting-guidance-followup-20261016.md)。
**同轮最新steering：本地Bonsai先评估、不启动。** 用户指出本机三进制27B速度慢且显存限制窗口／生成；只读核对runtime为disabled、64K上下文／16K生成，旧round5约31.11生成tokens/s、97.53%wall在生成，当前判断不适合本轮整流程稳定性campaign，未加载模型或更改配置。MiniMax仅在原27调用预算内继续已授权有限分支。压缩对照虽保97notes／194原段及IDs、系统与契约，却删除了NTT-GN011等来源完整性元数据并改变输入语法，不能称纯prefill单因素。基线B的M27 0/2、M3 discovery 2/2结构过但语义原子化不稳定，M3全局alias32K截断，原子门未执行；独立local METHOD诊断不替全局失败。详见[本轮记录](testing/drafting-guidance-followup-20261016.md)。
**2026-10-16 最新授权：两路有限复验。** 路A固定上一轮三文档97guidance联合输入及提示，比较stable MiniMax-M3 adaptive总生成65536与disabled总生成32768，各2次；仅当新65536实际length截断时再给一次131072。stable M3没有已证实可用的low/medium强度档或独立reasoning budget，本轮不换Flash。路B继续三文档联合归集，将要求／局部候选、alias决定、程序统一引用及来源、独立变量／完整语义簇原子拆解、合图复核和有界回查分开，用M2.7与M3复验。路A最多5、路B最多22，合计最多27次、全局并发2，无自动重试；每次原始失败保持，至少一个原始合格结果可按最小序号继续诊断下游，但不能把选择分支授重复稳定。原件、评分答案和请求响应仍在忽略本地 `.local/drafting-guidance-followup-20261016/`。本项仅授权这些实验，不改产品、真实模板、OCR模型、活动服务／DB／索引或部署，也不推定Qwen27B通过。执行结果见[两路复验记录](testing/drafting-guidance-followup-20261016.md)。
<!-- drafting-guidance-followup-20261016:end -->

<!-- drafting-guidance-minimax-stability-20261015:start -->
**结果更新（2026-10-16）：本轮8次有限生成已结束并停止新增调用。** 两版均为三文档联合输入，各模型同输入独立两次；严格自动消费0/8，其中超时3、预算截断2、原始JSON/封套失败2、完整JSON但来源/引用不合格1。这不是语义准确率；M3有局部正确观察，但没有两份完整有效归集结果。原子拆解、合图、集中复核和回查未执行，PDF/Qwen27B/真实改文/产品与活动系统未动。实际结果与任务边界改进见[本轮稳定性记录](testing/drafting-guidance-minimax-stability-20261015.md)。
**2026-10-15 最新有限授权：先核 Drafting 变量图谱流程的稳定性。** 用户要求提取 NTT／SCT／Word SCC 全部 guidance notes，并以三份文件作为同一项目的联合输入，经修改要求归集变量、原子拆解、程序合图、集中复核与有界疑点回查，比较官方 MiniMax M2.7／M3 的指令遵循。首轮同一联合输入每模型独立重复两次；后续按业务变量／语义簇开上下文，不能按文档隔断共享变量和跨文件关系。仅用伪段落标识核语义意图，不生成或采用完整真实改文；PDF SCC 暂不参加。原文、提示词、请求、响应、失败和未决保留在忽略目录 `.local/drafting-guidance-stability-20261015/`。本次明确允许该有限 API 流程试验，不恢复 OCR 训练、换型调参、实际模板修改、产品或活动服务／DB变更，也不由 M2.7 结果推定 Qwen27B 已通过。计划生成调用不超过20、绝对上限28、并发最多2；无自动重试或参数回退。
<!-- drafting-guidance-minimax-stability-20261015:end -->

<!-- oer-overnight-goal-20261015:start -->
<!-- oer-i20-progress:start -->
**I20已闭合，源码精确采纳及采纳后独审0Must：选中表格的完整物理成员可正常取用。** 完整27份保存结果逐值评价及不同作者独审通过：462表／4377行／15659格，原混合载体目标74表／262行／601格、234个额外闭包格均能取用，旧正文、完整chunks、strictFP及legacy完整JSON保持。最终234项测试通过、6项既有可选跳过；首轮1项失败及准备失败保持。2个main及2个既有test已精确采纳，fresh current编译15.906秒、637主类／42资源逐字节等于实际验证版本；790其他源码及453活动产物保持，owner20.719秒、峰值Job提交2420424704字节、进程释放，root亲收原工具exit0。完整实际结果独审0Must；采纳后不同作者已核全部4备份/当前文件、790其他源码、453活动产物、fresh637/42及失败保护，0Must。正常材料JSON由186128747降至156906407字节，仅指保存表示，不授实际prompt/token或语义改善。原I19“完整表选入待办”由本轮解决；字段、Notes／OR、有效显示及完整来源语义仍unknown。六类重点Goal实际active，下一项I21分节与页眉页脚绑定；0新OCR／模型，未切活动服务。
<!-- oer-i20-progress:end -->

**I19已采纳：正常Word解析保存完整表／行／格清单。** 完整27份Word实跑并经独立原XML逐项核验：227个实际加载部件、282个根、462张表、4,377行、15,659格全部对应；13张嵌套表和142个无独立正文行块的物理行明确保留，70个此前没有正文／格观察的部件也有实际加载记录。沿用同一次正常DOM和原部件哈希，不二次打开原件或调用完整observer。旧正文、结构、I17格位置、旧coverage、2,630个Chunk UUID／sourceHash／质量均保持，19 PARSED／8 PARTIAL不升级；81份旧JSON及81份新结果重复JSON字节和值均保持。227项测试实际通过、6项既有可选跳过；2 main＋3既有test已精确采纳，fresh current隔离编译14.360秒、全部634主类及42资源等于实跑版本，789其他源码／资源与453活动产物保持。新解析及两次材料构建71.110秒，32 GiB堆／48 GiB任务，峰值提交内存14.494 GiB，进程已释放；旧保存回放另34.890秒，两阶段合107.750秒。保存coverage增加18,319,575字节，ordinary材料合计仍186,128,747字节；这不是新wire／prompt或token测量。61混合／故事载体、11组模型整表闭包与语义仍unknown，0新OCR／模型，未切活动服务。下一步只修已保存清单到正常候选图的首个传递缺口，复用现有来源绑定／完整组机制，不由路径存在授填写含义；详见单本台账I19。
**I18已实测，保留现有共享编码：** 同27份来源的old／new各完整材料数组，共54次existing MetadataWire.write＋公开decode；54份实际解码UTF8字节逐项等于原输入，全部顺序、来源事实和unknown保持，不同作者实际复核0 Must。wire合计由63,453,143增至76,843,931字节（+21.103427%）；新wire比新raw JSON少58.714636%。最大完整单来源数组为项目PRE，52,958,914字节；这些是逐源完整数组及27份加总，不是单excerpt、真实选中请求、完整prompt或token。单次编译＋测量32.922秒，32 GiB堆／48 GiB任务，峰值提交内存16.970 GiB，所属进程全释放；0产品代码改动／新parser／OCR／模型／token API。I18提出的正常producer库存待办已由I19完成原件核验及源码采纳；下一步核已保存清单到正常候选图的传递，61载体／11组未知保持。
**I17已采纳：补齐每个已观察Word单元格的原件来源位置。** 完整27份原件实跑，15,606正常块／4,285载体中的15,659个已观察物理格，逐格与原ZIP内XML部件、行、表和137个嵌套父格精确对应；旧文字、顺序、正文和coverage保持，19 PARSED／8 PARTIAL不升级。旧保存来源81份完整JSON及新结果重复81份完整JSON字节和值保持。最终216项测试实际通过、6项既有可选回放跳过；4 main＋3既有test已精确采纳，fresh current隔离编译13.719秒、632主类逐字节等于实跑版本，787其他源码及453活动产物保持。原件解析加两次材料重建71.140秒，32 GiB堆／48 GiB任务，峰值提交内存14.917 GiB，已释放；旧保存回放另29.329秒，两阶段102.031秒。root亲看11张完整派生页及4份正常产物。每格来源已补齐，但61个混合／故事载体、11组整表闭包和235诊断中的1个嵌套案例继续unknown，不授新增识字、填写含义或语义分。
**I17代价与下一步：** 来源定位使保存的ordinary材料JSON由134,738,933增至186,128,747字节（+38.140286%），最大excerpt4,207,345字节（旧值3.765471倍）。这是现有wire共享编码前的JSON，不据此断言实际发送payload／prompt token同幅增长。I18先复用已有MetadataWire／PromptWire对27份old/new完整材料做精确往返与成本测量，再决定是否需要最小共性改动；不删来源事实、不绕最终完整请求token门。32／48 GiB只是按需占用的起步配置，可随实际余量继续扩大；本机常驻8080仍16 GiB，本项未重启或改runtime。
I16下条中的每格来源待办已由I17完成；I16整表selector与未知边界保持，原235／234诊断不改写。
**I16已采纳：Word空行／格的共性材料丢失已补回234／235。** 在检索后按真实来源代次、原件SHA、XML部件和表／行身份补齐已命中物理表，保原始chunks／content／引用权限和严格指纹；同一请求只保一份表，缺SHA、元数据矛盾或未解嵌套保unknown。最终104项契约实际通过、6项既有回放因缺环境跳过；完整27份保存来源32 GiB堆／48 GiB任务30.047秒，388实体／4115行／15058格精确保持、320引用全解，2630 chunks及27旧ordinary全JSON保持。最终版与前版81份完整JSON字节和值相同，0新parser／OCR／HTTP／模型。6 main＋6既有test已精确采纳，fresh current编译14.109秒、632主类逐字节等于实际版本，782其他源码及453活动产物／配置保持；采纳后独审0 Must。root亲看8张SCT／评分表／项目PRE完整派生页，PRE标题续行不授新填写位。235分母保持，1个SCT嵌套案例、11受阻组与61混合／故事载体继续unknown，不授新语义评分或整体来源质量；实际与备份见单本台账I16。32／48 GiB是起步可按余量增加，常驻8080仍16 GiB，本项未切服务。
下条I15中的235格为当时诊断快照，其ordinary传递待办现已由I16补回234／235，剩余未知不缩分母。
**I15已采纳／新内存已实跑：** 正常Word原生分节事实保全的3个main／5个既有test文件已最小采纳；46项契约、完整27原件及不同作者复核通过，32 GiB堆／48 GiB任务串行85.078秒，全部释放。144源节／16870成员与原XML精确对应，旧15606 normal／graph块及正文／原coverage保持，19 PARSED／8 PARTIAL不升级；fresh current编译14.344秒、632主类字节等于实跑候选，I13保持，未切活动JAR或服务。root已亲核G301／SCT完整页及26块新Notes窗口；owner／法律适用与语义质量仍unknown。235空表格行在normal／graph保留、ordinary被旧blank筛选排除，7份文件的共性首失继续处理，不授ordinary结构全集。项目PRE（base tender）继续在范围内，不能与已排除的SL PRE参考库混同；39／217分母保持。
**内存政策及I14闭合（后续I15实测见上条）：** 后续完整OER离线Java任务采用32 GiB堆／48 GiB拥有进程内存起步，按需占用；执行前查主机及并发余量，实际需要更多继续扩大，16／32 GiB均非永久门槛。共享启动缺省32768 MiB，显式配置仍优先；当前8080实际16 GiB及runtime保持、不重启。I14已按原16／24／32 GiB计划结束：完整七页正常缓存复跑440.563秒、14命中／0新provider与HTTP，两消费者及最终验证通过、owner释放、1444pins无变化；CPU身份2／详细7另计。工程缓存通过，来源仍PARTIAL／needs_review，I12原失败不改写。I15已按此政策完成完整原件验证及源码采纳，不由节邻接授Notes适用范围。
**I12源审已闭合／I14已运行：** 同177位置及相同规则，正常主路124保留／45漏／8改、MinerU137／33／7，均与final05净变化0；665语义义务每分支仍unknown，83旧正确未重证。CPU19编号候选经原页／实际裁片审为19/19，但effective body仍0/19，不能合称全表单质量提升。I14以1800秒总窗／1680active、0新provider严格复验真实成功缓存，CPU身份2／详细7另计。Word原生section首失的下一修复仅在shadow，生产冻结到I14终态；Notes适用与owner不由节邻接推定。
**I12／I13最新实际结果：** 完整七页双OCR冷跑1130.485秒／14任务全部释放，APL后续触发共享字符早门而停止，warm未执行。I13已正式删除错放的三行早门，保完整来源／unknown／最终实际请求token门；59项适用测试通过，采纳后完整AoA／APL保存结果约5.55秒2/2严格通过，0新OCR，Annex／H273组同实现保全。旧I12失败不改写；新来源独审与I14零新provider缓存复验分别继续。源码采纳不表示活动服务切换或来源语义通过。
**I11.4／I12当前状态：** 两完整文件的273组材料已按实际Java核完，69组在整组selected的120000字符早门受阻，首例为短正文而非单独大表；继续按完整成员／unknown／来源绑定不变、最终完整请求token门保留的最小共享改动推进。I12最终plan02经root及独立复核后已启动隔离owner并通过readiness，准备完整AoA4页／APL3页冷跑与成功任务复用；调用／结果以实际收据为准，下方“未启动”是此前快照。单本HTML追加I11.4；不把工程阻断定位算来源质量提升。
**I11.3大堆实测已过保存／候选图：** 16 GiB堆／24 GiB拥有任务，完整Annex与AppendixH保存结果各一个新JVM，共38.062秒；完整SourceDocument两次回读的原始blocks／正文／coverage／native证据保持，候选图已生成，OOM未再现，0新解析／模型。普通材料再被整组结构材料120000字符门阻断，另按共性首缺查全范围单元／大字段，不混同内存、不删原始证据。旧失败保持；跨Windows／WSL的I12预算分别Java24 GiB与WSL32 GiB，上限合计56 GiB，不冒称一个跨OS32 GiB硬限，实际模型仍未启动。
**最新内存要求：堆配置大方，不再用偏小4 GiB卡住完整文件检查。** 新OER离线保存／正常Java验证先用16 GiB堆、24 GiB拥有任务总内存（含CPU整体可32 GiB），根据本机／目标250 GB实际余量继续调整；缩减拷贝不作为增堆前提。本机常驻后端当前已16 GiB堆，启动缺省也从2调16 GiB，未重启活动系统。旧冻结脚本／失败保持，用已成功的102页保存结果做独立大堆校验，不重跑原生／模型；各层准确性门不因增堆降低。
**I11.2真实结果：** 两完整文件原生任务已返回Annex47/47页＋AppendixH55/55页、306方法观察，11次分批请求，正常解析72.625秒，旧临时PDF锁阻塞未再现；第二轮所有受管进程释放。随后离线SourceDocument保存回读检查在4GB Java堆OOM，graph／普通材料未执行；保原始失败，只评估保存输出，不重跑原生或模型。方法观察不当来源正确数，正文／结构与内存首缺继续核。下句“运行中”为此前快照，最新以本条及单本台账I11.2为准。
**I10代码门完成、I11实际运行中：** I10的provider级精确成功复用／仅补缺失任务已冻结并经不同作者复核，最终43项直接契约测试通过；历史命中、新HTTP和生命周期分开，坏CAS／不完整／释放不明不能授成功。真实缓存与来源质量未验，不授陌生文件首跑提速。I11完整Annex47＋AppendixH55页原生复验首次因本地测试启动器单root约束在解析前失败，102页未执行及释放证据保留；最小包装修正通过真实子进程继承／释放自检、root重审plan02后已实际启动，无自动重试。root已补看G301/SCT完整Notes／选项页，正常producer完整成员和显式引用缺口另列，不重复现有整表包装。单本HTML追加I10/I11；活动系统、模型与原件边界保持。
**I09已完成共性盘点：** 48来源位置／39解析原件／217逻辑输入保持，48原件SHA新核；正常结构、任务与历史失败按层区分，I08不扩用。当前选择I10的provider级成功复用／失败续跑，共享详细双路契约不降级；并准备I11的完整Annex47＋AppendixH55页原生复验，验证已有释放修复而非重写同一补丁。此时尚无I10/I11新模型或原件执行，不授来源提升，详见修订路径与单本台账I09。
**重启回执：2026-10-16 00:58:25，路径文档已先完成修订与不同作者复核，新 Goal 创建工具随后返回 active。** 新主线按修订路径的共性覆盖账与跨文件验证执行；旧局部成果与未完成范围保留，未新增模型执行或活动系统变更。
**2026-10-16 最新执行顺序：用户已删除旧 Goal，要求先修改实施路径，再创建新 Goal，并先解决大面上的问题。** [修订路径](specs/oer-recognition-evolution-path-20261015.md)现以全范围共性缺陷覆盖账为第一步，优先按缺口路由／精确复用／失败恢复、正常结构生产与完整文档组装；I08 冻结为待跨文件验证候选，APL 19/19 仅保开发回归，不继续主导迭代。创建前不推定 Goal 已激活；创建后以工具返回及执行状态记录为准，08:30 仍为进度检查点，完整范围与各层验收不缩减。
**2026-10-16 最新约束：防止方案过拟合。** APL 单页 19/19 仅作已暴露开发回归；冻结工程规则后，须在未参与本轮规则选择的其他完整文件／文档家族验证收益、误触发及旧正确回退，并覆盖普通正文、表格和可达竖排／多栏控制。历史已暴露来源不称 blind；不同来源分别报告。禁止按文件名、固定页号／坐标或已知答案加特例；跨文件失败保留原结果，先回查通用触发与适用范围，不继续围绕原页扫阈值。
**同轮最新汇报要求：只维护一本 HTML 台账。** I00 起各轮按“作用文件、问题、办法、实测成果、下一步”追加到同一 `logs/index.html`，不再生成多份轮次网页；已完成的定位、失败和真实效果分别用人话说明，技术证据折叠保留。下句“独立 HTML”按本项最新约定执行。
**2026-10-15 最新授权：持续小步优化现有 OER，准备北京时间 2026-10-16 08:30 进度验收。** 用户要求建立 Goal、每轮写独立 HTML 日志，由根代理审核监督并查看难点原页；连续三次可比尝试无来源质量收益或关键缺陷减少时，停止当前方向，查一手经验后在现有技术栈中选最小方案。可安装现有栈相关依赖，不引入其他技术栈；沿用冻结模型与已选生成配方，不训练、换型或借机扫参。按[小步演进路径](specs/oer-recognition-evolution-path-20261015.md)推进，日志入口为忽略目录 `.local/oer-recognition-evolution-20261015/logs/index.html`。该授权恢复本路径的代码、适用自动化与有限本地原件尝试；保原件／gold／fixed05／Local05和失败，活动服务／DB／索引／部署边界保持。验收时间是进度检查点，不自动把未完成质量门标为通过。
<!-- oer-overnight-goal-20261015:end -->

<!-- recognition-evolution-path-20261015:start -->
**2026-10-15 最新推进方式：先写实现路径，再小步迭代。** 用户要求根代理担任审核人，重点查看难点原页及正常输出，按首个实际丢失层提出针对性调整。入口为[识别引擎小步演进路径](specs/oer-recognition-evolution-path-20261015.md)，承接既有 ENG／EAC，不建立平行解析器。本轮仅完成路径文档及入口同步，代码、难页视觉审计和新实验均未开始；后续每轮固定输入与一个主要变化，记录完整分母、旧正确、耗时、未知和回退，再由审核人判定下一步。现有模型冻结、原件／gold／固定成果和活动系统边界沿用下文已确认规则，既有实际结果与失败保持。
<!-- recognition-evolution-path-20261015:end -->

<!-- recognition-repair-authorized-20261015:start -->
**同轮资源补充：用户明确目标超算平台有 250 GB 高速内存，并要求放大预算。** 本轮视觉原始数组采集上限调整为每页 512 MiB，完整 provider 响应及 Paddle page_json 投影上限各 1 GiB；它们是按需使用的单请求边界，不预分配，也不改变模型、输入分辨率、生成配方或来源通过标准。原生 PDF 传输分批与 8 MiB 响应边界另属已修契约，不混为该视觉预算。

**2026-10-15 最新执行：识别运行修复、完整画图与本机正常入口接线已落实，表单来源质量仍未通过。** 原生 PDF 文件映射释放、Linux CPU 身份观察／健康检查、真实 cgroup 接管与释放、完整双视觉采集／投影容量和正常启动配置已修；完整 AoA 4 页＋APL 3 页经正常 Java 实际完成，2 次身份＋7 次详细请求、14 次 provider 全释放，原件保持。常驻入口另以真实完整 APL1 双解析通过后接入 8080，当前 OCR enabled／available 均 true、mode local、18780；仅重启本地后端并新增 BackendOcr，15 项目及其他配置保持。完整[路线图](diagrams/oer-recognition-after-repair-flow.md)与[实测记录](testing/oer-recognition-repair-20261015.md)区分代码、实际调用、来源和活动接线。两原件仍 PARTIAL；177 条文字子集正常消费为124保留／45遗漏／8改字，57 字段／74 写区／11 关系因缺实际语义声明保持 unknown，R157 旧 correct 83 条未重证，不授完整语义提升。不训练、调参、采用未过门 LoRA；原件、gold、fixed05／Local05 与各轮失败保留，图纸识别后排除。没有活动项目上传／写 API、索引重建、浏览器业务或目标超算验收；常驻服务为本机手动管理，无新增 timer。
<!-- recognition-repair-authorized-20261015:end -->

<!-- drafting-typed-graph-workflow-20261015:start -->
**2026-10-15 当前统一设计：NTT／SCT／SCC 先综合归集全部修改建议／编制要求，再反推变量并保多对多来源账；原子语义能力形成带固定类型与证据的结果，程序组合影响链并合图，集中模型复核，疑点允许有界重点回查。** 变量值、影响、相互作用和修改意图分轴；每变量／处理点完整语义簇使用独立上下文，新增和回查均先经累计预算门，未知不强归类。方案和[流程图／候选契约](specs/drafting-typed-graph-workflow-20261015.md)已持久化为 proposed／design-only；本条不启动其模型、产品、解析或服务执行，也不追认自动发现和生成已过门。原 DYN／ENG／EAC 门保持。
<!-- drafting-typed-graph-workflow-20261015:end -->

<!-- scc-pdf-variable-extraction-isolation-20261015:start -->
**2026-10-15 用户授权的另版 PDF SCC 独立变量提取已完成本地原生文字＋人工全文分析。** PDF `1bebab1a…` 与现用 DOCX `9aa2fa06…` 分别绑定来源；66页、跨页归并后74处理点候选、144逐字引文与155标记候选处置保留。清单、页图和对应证据只存忽略本地目录，Word仅列人工候选，不回写现有catalog／项目或移植旧默认／条号；`targetOverrides`仅是人工目标容器。此轮没有模型／OCR／训练／索引／服务或DB操作，不授自动引擎或动态生成通过。详见[提取与隔离记录](research/scc-pdf-variable-extraction-isolation-20261015.md)。下方DYN仍仅规划实施，本轮人工清单可作后续开发样本；原ENG／EAC质量门保持。
<!-- scc-pdf-variable-extraction-isolation-20261015:end -->

<!-- all-supplied-source-reparse-20261015:start -->
**2026-10-15 最新用户要求：按当前代码重新解析全部范围内文档，与最后训练后的来源问题比较。** 本地赛方48件逐字节重核后，39件进入解析，3件组成元数据、2件图纸、4件隔离评价答案分别保留处理状态；不再把固定六类加AoA/APL的186输入称全部原件。当前实际运行、同源完整分母和旧正确保持见[全量重解析与历轮对照](testing/oer-all-document-reparse-comparison-20261015.md)。本要求恢复本地解析效果检查；沿用既有模型与配方，不新增训练、调参或采用未过门候选，不覆盖原件、gold、fixed05/Local05、活动DB/索引/服务。其他SL版次按实际可达性及独立身份处理，不能套用旧版页范围。原生CPU结果、完整双OCR、来源质量和业务验收分别报告；未运行或失败保持，不能用进程退出或字数增加授质量通过。下方旧暂停表述按历史时序读取。
<!-- all-supplied-source-reparse-20261015:end -->

<!-- drafting-template-adaptation-plan-20261015:start -->
**2026-10-15 最新设计范围：Drafting须适应NTT／SCT／SCC模板变量增减、条款重编号及内容变化。** 先按[前置能力与任务图](specs/drafting-template-adaptation-prerequisites-20261015.md)盘点支持格式、完整处理点与现有能力，再沿DYN-00–14的依赖补齐分析修订、条款／处理点对应、默认／派生依据、关系、动态catalog及原件生成。识别覆盖星号、井号、无标记空白及编制说明；同编号或相似标题不证明同义。原ENG／EAC为唯一来源修复与质量门，已有能力复用、缺口归首个丢失层，不建平行parser。此轮仅规划，未启动实现、真实模型／OCR／原件质量、索引、服务／DB变更、Goal或定时任务；不恢复训练、效果或目标部署验收。
<!-- drafting-template-adaptation-plan-20261015:end -->

<!-- local-backend-main-upgrade-20261015:start -->
**2026-10-15 用户已明确授权本地后端替换重启，现已执行。** 8080 已安装 main `4bec277` 的已绿构建，包含 Vetting PM 规则补齐和 OER 有界传输修复；V15→V22 的必需数据库增量先在完整副本验证，再安装，15 个原表行数保持，旧包与原库保留。当前后端 PID31816，JAR SHA `22926e3dc74abb9b38009e054f56eb60997c5f93590f487bdcc5add78afa3c6f`；10 项只读 API/代理检查通过。前端、运行配置、16 GiB 后端堆和独立原件任务保持，默认 Ollama 不可用/OCR关闭仍如实保留，不授模型或业务效果通过；详见[本地后端升级记录](testing/local-backend-main-upgrade-20261015.md)。本项仅覆盖该次本机后端升级，不授权云部署、模型训练调参或其他活动服务切换。
<!-- local-backend-main-upgrade-20261015:end -->

<!-- native-transport-repair-20261015:start -->
**2026-10-15 指定原件首轮真实解析已执行并保留失败，必要传输修复的适用自动化已绿。** 首轮 186 完整输入账本为22返回未评分/5失败/1中断/158未执行，GCC/SL实际发生完整context物化OOM，GCT/SL合法multipart触发1MiB字段限制；不以代码绿灯关闭这些来源问题。最小修复保完整原件和全部证据，流式文件上下文按64页/32MiB分批、响应读取8MiB受限、oneShot禁止重发/重定向，失败/清理异常/未执行及各批真实CAS保持。Java full03 2788通过/0失败错误/123原条件skip（集合不变），Python full02 1642次执行通过/0失败错误skip（1533唯一ID、旧多重集保持）；独立两轴审查已收口。修后原件比较仍须独立执行、保历轮完整同源分母。详见[原件重解析与传输修复](testing/oer-fixed-source-reparse-and-transport-repair-20261015.md)。图纸/SL技术范围、未采用候选、无新训练调参、其余效果/E2E/部署暂停边界保持。
<!-- native-transport-repair-20261015:end -->

<!-- fixed-six-reparse-authorized-20261015:start -->
**未决来源落实：** 后续字段语义训练的原七页是本次赛方 AoA 扫描件物理 1–4 页与 APL 分包商表物理 1–3 页，不在固定六件内。为落实用户“主要看之前未决问题”的要求，效果阶段在六类固定文件比较外，一并按原 57 字段/74 写区/11 关系完整分母复测这七页，保留原正确项与未知项；不扩大到其他训练数据或下载新资料。
**同轮补充：对照不局限于 fixed05。** 以固定六类文件历轮训练/候选采用与引擎修复账本中仍未决的内容、结构、定位、入口协议和旧正确保持问题为验收主线；逐项关联最近可用同源旧结果、后续训练产物及当前实际运行身份。训练loss、产物存在或局部入口成功不能自动关闭来源问题；未采用候选与当前运行配方分别记录，不因历史训练恢复新训练/调参。对可重算且分母相同的前后证据判断解决、改善、未改善或回退，缺证和未执行保持开放。
**2026-10-15 最新用户授权：先完成当前 Vetting 提示词改写、能力补齐和适用代码自动化，再重解析固定 NTT/SCC/SCT 模板及 GCC/GCT/SL，比较新引擎是否改善。** 此项只恢复指定固定文件的解析效果比较，先核原件身份、既有版本、完整分母和可用旧输出；沿用现有模型与运行配方，不训练、不调参、不进行检索/重排或下游业务评分。新输出与评估另存，不覆盖 fixed05/Local05、原件、gold、活动数据库/索引或活动服务；图纸仅路由后排除，SL 的既有技术范围与版本隔离保持。缺旧基线、证据或未执行项如实列出，不能以新旧文本数量或成功退出代替保真改善。当前仅准备身份与计划，实际重新解析须在本轮代码自动化收尾之后执行。
<!-- fixed-six-reparse-authorized-20261015:end -->

<!-- vetting-policy-complete-20261015:start -->
**2026-10-15 Vetting PM 规则已按原业务改写并持久化，能力差距已补齐。** 十二规则、七类、六步原顺序、13 字段与官方列数保持；原文/运行规则/44→69映射及实际接线见[提示词保全说明](specs/contract-vetting-system-prompt-competition-20261015.md)和[本轮实施与验证](testing/vetting-competition-prompt-implementation-20261015.md)。本轮 Java full02 为 2,770 passed/0 failures/errors/123 既有条件 skipped，前端167通过、默认npm类型检查与隔离构建通过；未改Python244文件与旧1636绿灯版本逐字节一致，明确复用、不声称重跑。自动核对正向需有该项完整必需来源并实际同包提交，缺证不授✓；人工结果独立。此为代码/契约结论，原件效果按上方最新授权进入独立阶段。
<!-- vetting-policy-complete-20261015:end -->

<!-- five-container-limit-20261015:start -->
**2026-10-15 用户新增比赛硬约束：最多使用5个容器。** 后续部署方案必须按此重新核对；具体计数是否含全部镜像/固定服务、临时Job、init/sidecar尚未由本次文字说明。不得将5个Pod自动等同5个容器，或假定顺序临时Job天然不占名额。当前带coordinator完整部署路径为MySQL/Qdrant/backend/web/coordinator五个常驻容器加一个活动GPU Job，峰值6，尚不满足该约束。

部署建议（只读评估、未实现/采用）：将Vue构建静态资源交由Java提供，形成App、MySQL、Qdrant、CPU coordinator、GPU执行槽五个角色。若仅限同时运行数，可在前端合并后保留串行GPU Job；若限固定五容器/镜像，则需统一GPU执行镜像与任务协议，在独立Python/原生运行环境中顺序启动冻结模型进程，并建立真实进程树释放/恢复证据，不能沿用虚构Job身份。尚未验证AIOP进程管理权限、合并镜像/依赖、每上传文件<50GB和目标运行。模型不再优化、真实效果继续暂停；本记录不授权构建、部署或服务变更。详见[五容器准备分析](research/hackathon-first-time-preparation-20261015.md)。
<!-- five-container-limit-20261015:end -->

<!-- main-canonical-20261015:start -->
**2026-10-15 当前开发入口已按用户要求统一到主目录 main。** 已验证的统一提交 `4108497` 已快进合入，其他本地分支按可恢复引用/bundle/未提交字节快照归档；原工作区和忽略资产保留，当前归档状态与恢复入口见[main 统一与归档记录](testing/main-consolidation-20261015.md)。下方隔离分支名称按开发历史读取。代码/环境与真实效果分开，效果验证仍暂停，原 OER 要求不缩减。
<!-- main-canonical-20261015:end -->

<!-- model-freeze-and-cac-notice-20261015:start -->
**2026-10-15 最新用户决定：不再调模型。** 停止新增训练、微调、模型换型比较和模型参数消融；沿用现有模型与已选运行配方，后续重点转到环境配置、部署兼容、必要工程/业务缺陷修复及比赛交付。历史条件训练提案保留为历史研究，不构成继续执行依据；不得借部署适配开展新模型优化。此前真实模型/原件/SL/端到端效果验证暂缓保持，不因本决定自动恢复，也不追认任何质量或 H800 门已通过。未操作活动模型进程、服务、数据库或定时任务。

**赛方本次通知已确认：** Smart QS Hackathon 2026 / Contract Advisory Challenge；Project Summary 于 2026-10-28 提交，须中英双语；48 小时比赛结束全部交付截止 2026-11-06 上午 10:00。原型须上传 AIOP 且可运行，每个 AIOP 上传文件严格小于 50 GB 并通过安全扫描；其他交付按通知经邮件及统一命名提交。评委后续会用规模/类型相近的新资料测试。用户2026-10-15明确更正第2项为NTT、SCT、SCC，格式为Word `.docx`。业务结果、展示及手册的准确格式和待确认项见[赛前通知核对及准备清单](research/hackathon-first-time-preparation-20261015.md)。截图未明确时区、摘要截止小时及正式开赛时间；不据本通知推导赛中改码、训练或配置变更免扫描。
<!-- model-freeze-and-cac-notice-20261015:end -->

<!-- current-consolidation-and-retirement-20261015:start -->
**当前代码/本机环境阶段已收口，按用户要求停止在效果验证之前。** 最终 Java full09 为 2,706 通过/0 failures/errors/123 既有外部条件 skipped，另有两历史重放类及两方法显式排除；Python recovery06 为 1,636/1,636、独立归档恢复 6/6；前端 166/166、五脚本、类型检查、构建及本机依赖检查通过。50 个 refs（49 个分支引用及 `origin/HEAD`）全部已覆盖。九项退役不计通过/跳过；旧失败与未执行门保持，详情见[最终实施记录](testing/consense-integrated-implementation-20261015.md)。不自动开展真实模型、原件、SL、端到端或目标部署验收，完整质量目标未 complete。

**2026-10-15 最新补充：先完成当前环境/代码自动化，统一代码分支，退役旧生成数据重放依赖；效果验证仍不开始。** 用户已确认未手工保存旧资产，并要求清理历史生成数据。旧兼容 receipt/core 回放 8 项及历史 64-query capture 回放 1 项已按此新指示明确退役，不计 passed 或 skipped；原失败紧凑记录保留。缺失资产没有实体可删，手写源码及生产可选兼容校验没有删除或放宽，当前自足的身份/SHA/AST/缓存失效保护继续验证。全部本地及已获取远端代码分支现统一到 `codex/consense-integrated-20261015`；逐分支核对后保留已有较新实现并补齐合并关系。赛方原件/gold/固定基线、活动服务和数据库不因分支整合切换；完整 OER 质量门仍未验收。
<!-- current-consolidation-and-retirement-20261015:end -->

<!-- automated-validation-only-20261015:start -->
**2026-10-15 最新用户边界：环境与代码实现的自动化测试继续完成并要求绿灯，效果验证暂不开始。** 包括本地代码回归、类型检查、构建及独立代码审查；赛方原件正常流程前后效果对照、模型效果评分、SL 版本比较及其后的业务效果验收全部暂缓。失败、缺精确历史资产和中断原样保留，不删断言或 skip 换绿。该指示覆盖下方“自动化后立即进入原件效果验证”的执行时序，不缩减原 OER 规格、完整目标或质量门。
<!-- automated-validation-only-20261015:end -->

<!-- integrated-implementation-authorized-20261015:start -->
**2026-10-15 用户已明确授权统一 spec 代码实现及自动化测试，目标北京时间今日 08:30。** 新指示覆盖下方本次规格编制期间的 spec-only／不启动 Goal 表述；原 08:30 目标已错过，原截止 heartbeat 已 PAUSED。本轮适用代码/本机环境自动化完成后按用户要求停手，效果阶段不自动开始；完整目标未 complete，本次 Goal 工具返回无活动目标。原计划的首要真实核验仍为赛方示例原件正常 OER 修复前后效果（同范围／同分母／旧正确），须待用户恢复效果验证后才执行；只有显著提升再做后续验收，SL 对比后置。端到端／浏览器验收先略过，不追认为已过。实际部署／活动服务或 DB／fixed05／Drafting／gold／权重发布边界保持。开发隔离分支为 codex/consense-integrated-20261015，既有状态、失败与未过门保留；详细当前进度在本地 .local/state/consense-implementation-20261015/execution-state.json，代码／契约与真实来源分开。
<!-- integrated-implementation-authorized-20261015:end -->

<!-- unified-spec-entry-20261014:start -->
> **2026-10-14 当前总体实施入口：** [统一实施与验收 spec](specs/consense-oer-vetting-advisory-integrated-20261014.md)及[统一任务图](specs/consense-oer-vetting-advisory-integrated-tickets-20261014.md)。OER 原 D1–D10／EAC01–22／ENG-00–10 按[受保护引擎子规格](specs/oer-engine-integration-repair-20261014.md)完整保留；产品问题 PRD01–08 与旧总 AC01–20 在统一入口逐项承接，业务成功不关闭 OER 来源质量门。下方原正文与状态保留原语境，已实现起点不重列未修，未验收／失败不追认通过。本次只调整规格与导航，Advisory 已停止测试保持，不启动实现、模型、训练、索引、自动 Goal 或部署。
<!-- unified-spec-entry-20261014:end -->

**当前引擎修复规格（2026-10-14）：** [整合与来源保真 spec](specs/oer-engine-integration-repair-20261014.md)及[ENG 本地任务图](specs/oer-engine-integration-repair-tickets-20261014.md)已发布为 ready-for-agent，沿用已确认的正常上传／解析／来源回取验收接缝。先完成观察先行、身份与阅读规则、布局传输、按区域补读和完整结构消费；本次仅写规格，不启动后续实现／训练／部署。主／交付首批修复、未验证门与 SL 后置状态在规格内分别记录；下方旧状态按历史读取。

**2026-10-14 引擎整合第一批修复已验证；整条自动解析链与真实来源质量尚未验收。** 已将主工程和独立交付的最终scope/role判断从文件名及展示fileKey移到显式用途和绑定原件的身份；未知文件保留原文与目录，显示身份待确认，确认前不进入可信业务源集，重复filename排除复用共同scope。用户显式范围、已确认答案/模板隔离和历史fixed05保持。旧绑定若仅靠旧默认角色，会保持pending/stale，未改活动数据库或重建索引。

独立交付另修PDF metadata图纸提示：弱提示仅形成UNKNOWN候选并保留原始Title/Subject；无确证时在详细parser前进入IDENTITY_PENDING，原件与SHA保留、页数未知，不冒称blank/成功解析/已确认图纸。显式drawing及CAD强格式排除保持；可信exact-byte非drawing身份可覆盖弱提示。两个scope消费端均拒绝pending由显式tender/package绕过。无metadata提示的真实PDF图纸自动身份仍未完成，主工程未虚称新增该自动能力。

验证：主工程87项、独立交付112项相关契约/内存数据库测试通过；每仓另19项canonical测试在JDK回环连接初始化失败，业务断言未执行，保留unverified，不报全绿。两仓前端类型检查及三语组件检查通过。原件字节登记与刷新测试含实际原件+人工parsed-state fixture，不是完整来源新解析质量。未调用真实模型/训练、未部署或发布权重、未核活动服务构建或浏览器验收。证据：主workspace`.local/state/oer-engine-integration-fix-20261014/root-result.json`。

架构调查主线已明确；下一批复用现有ParsedDocument/DocumentBlock与canonical结构，打通初步native/OCR/layout观察→Java身份/版本→阅读规则→按缺口补读→同源坐标/完整组组合。旧/ocr已有文字bbox，但上游未提供完整布局及原始polygon/来源契约；该接缝尚未接通。SL多版本工作按用户最新指示延后到引擎修好以后，目前仅目录登记及初步元数据探查，未下载官网大PDF、未启动全页版本比较或加入训练。以下既往记录按各次历史状态读取。

**2026-10-14 用户新增通用性与版本隔离规则：解析与路由不得把 SL 固定物理页、附录代号或本次样本答案写成跨来源判断。** 文件名、PDF Title/Subject 是身份候选；仅凭这些弱线索不能终局排除整份文件或确认其标准/项目事实角色。身份确认应保留实际内容/格式证据和版本来源；用户显式范围、2d/2e答案隔离、可信原件SHA注册继续有效。已冻结且原件SHA绑定的历史页范围只用于该版来源范围/库存校验，不推广到其他版本；人工source-reviewed框、读序和关系属于显式采用，不能冒充新原件自动能力。

本次主工程与独立交付只读审计及隔离CPU复现已证实：文件名可直接改变业务源集排除/角色，交付版PDF metadata可触发整份drawing跳过；另有VettingService非canonical文件名过滤。上述产品分支尚未修复，未部署。已检查通用入口未发现“SL第几页/APA或APC必为图纸”的算法分支；1127..4300命中为冻结基线库存guard，不删除旧证据。证据：`.local/state/oer-engine-hardcode-audit-20261014/root-audit-summary.json`及同根CPU原始输出。

用户另提供April2025 Batch3 SL并授权收集官网可得全部SL版本作对比。各原件按实际版本和SHA隔离，保存官网目录/下载来源/失败及不可达状态；旧基线不覆盖，不把相近版本或相同条文随机拆入训练与评测。新取得资料先留版本对照区，训练/校准/评测用途须在同源重复检查后另作明确登记；本次资料收集与原生结构对照不自动增加训练或质量分。

**2026-10-14 用户明确要求按整套解析引擎重新审视架构和数据流，先整合既有能力，再按真实残差决定训练。** 当前架构包含PDF原生文字/坐标/表格工具、Word POI/OOXML、PaddleOCR-VL1.6与PP-DocLayoutV3、MinerU2605及其布局/识别辅助，以及独立交付中的Camelot/pdfplumber；不能把全引擎概括成纯OCR或整页自由JSON微调。完整标题、表单编号、页内栏目和版本可作为文档族与子类型阅读规则依据；规则定义字段角色、锚点、读序、分支和关系，不预置当次原件值或未填状态。

本次已只读核对16个源码身份及已有真实运行证据，未调用模型/HTTP或启动训练。已有双解析器规范化、整区域/整表组选择、canonical units/parts/relations和下游model material应优先复用。已证实的当前接缝包括Java先parse后登记身份、扫描OcrResult仅text/confidence/lines、独立交付与主工程表格投影能力不同；完整parser的已有成果不能自动视为旧/ocr入口已接通。下游embedding读取原文窗口，业务模型消费选定完整来源单元和必要结构/引用；完整glyph/operator/CAS/软件审计保留在证据层。

后续最小实施优先打通标题/身份观察→阅读规则→原生/视觉任务选择→同源坐标与结构组合→完整语义输出及正常消费。近期整页RGB+prompt生成全字段JSON的训练不作为整个引擎主实现；只有工具/规则后仍存在、且有完整合格监督的残差才安排相应模型训练。本次仅架构核查与方法记录，未实施上述改造、未授新增质量或泛化；完整原适用范围与验收门保持。Root实际Goal工具已读回paused，未调用complete或暂停，自动Goal工作保持停止。

证据：`.local/state/oer-engine-flow-review-20261014/architecture-dataflow-review.json`。下方R158及更早状态按历史读取。

**2026-10-14 R158 当前状态：状态真实数据与参考修订已独审；独立校准家族仍缺，Goal继续active。** 本轮为真实数据和方法调查，0模型/GPU调用、0特征提取、0训练更新、0新增质量点。既有已暴露七页target仅1个filled与73个unfilled，不能拆成独立三家族。新IRS原件单次HTTP200取得；六完整表单页539项已不同作者逐项核验：340文字写区为115已填/225未填，178勾选框为2选中/176未选，21模板角色观察另列，不作unknown第三类监督。FEMA完整三页165人工状态参考为44已填/121未填/0unknown，隔离仅作评价；独审发现2框不完整后fresh修订，最终独审确认165有效写区/context、其余163单位完整保持、状态身份不变。PHMSA候选一次请求HTTP403，未重试/未取得PDF，独立校准家族仍缺；head与特征运行未准入。原同74写区31正确/0错误/43未知、状态和值各1正确/73未知、57完整字段全未知、11关系2正确/9未知沿R157，未新跑或授分。

先取得有真实已填及未填文字写区的独立校准家族，完成使用依据、完整双视图和不同作者状态复核；IRS同出版集不拆cal，FEMA答案和坐标继续与训练准备隔离。未执行的三分类提案改为受支持文字写区的filled/unfilled二分类加完整性、功能角色、控制类型和低置信弃权；checkbox分域，21模板常量不凑unknown类，状态头不生成原文值。数据、校准和精确运行预算通过后才做一次固定可行性对照；正常Java typed表单消费、完整字段/关系和旧正确仍须来源验收。连续3次可比实际无来源收益或关键缺陷减少即停该方向复盘；数据调查不重置此计数。

FEMA仅评价、Root与训练准备方未展开其具体答案/框；IRS六页来源参考不等35页全源或独立样本。状态头尚未实现/运行，数据参考不重置实际无收益计数。原普通CER≤0.1%、关键零错漏、完整表格/表单及定位跨页、正常最终parser、旧正确和独源门均不缩。默认BF16及必要FP32状态、原件/gold/旧失败/fixed05/Drafting/活动服务数据库保持；图纸仅身份路由后排除，未部署或发布权重。

证据根`.local/state/oer-quality-persistent-20261013/semantic-field-alignment-01/`：`state-data-readiness-root-result01.json`、`state-method-decision-02.json`、`state-irs-source-independent-review-01/review-summary.json`、`state-fema-source-independent-review-02/source-review-summary.json`及`report/state-data-readiness-01/publish-receipt.json`。下方按历史状态读取。

**2026-10-14 R157 当前状态：native唯一行关联与覆盖观察已完成完整来源复核，新增4项正确写区；质量Goal继续active。** 单次CPU实际1.984秒、exit0、worker已关闭，未使用Job；0模型/GPU调用、0训练更新。完整七页同74写区定位31正确/0错误/43未知，对R156的27正确/0错误/47未知新增4项：三处独立Occupation及option(b)见证人签名写行。R156全部27正确写区、16正确分区、TITLE首行状态和值及原48正确保持，未发生回退。实际20组/31行/6无锚标签；21 native词法原子12绑定旧组、4新增候选、5弃权。131补充观察为20个原编号候选及111原字符片段，不是131字段或新增来源分数；不同观察种类不合成准确率。写区状态和值仍各1正确/73未知，57完整语义字段仍全未知，11关系2正确/9未知沿旧。局部来源进步确认，完整来源/正常最终parser/独源泛化仍未通过，候选整体未采用，Goal保持active。

继续将无冒号行内placeholder/角色与原编号条目关联到完整写区和语义；原source窗口不能直接当writingBbox。填写状态另行补独立数据与有限输出方法：现装任务没有已验证的state分类头，不能由空OCR或mask判未填，也不续扫自由JSON提示。保持完整57字段/74写区/11关系、原正确、正常parser与独立来源标准；连续3次可比实际无来源收益或缺陷减少即停止该方向追加。

状态方案仅prepare-only：冻结视觉特征配有限分类头尚未执行，也未建立所提新状态数据/家族split；不得当新能力或泛化。默认BF16及必要FP32训练状态保持，原普通CER≤0.1%、关键零错漏、完整表单/表格类型状态值归属及跨页、正常最终parser、旧正确及独源门不缩。原件/gold/旧失败/fixed05/Drafting/活动服务数据库保持；图纸仅身份路由后排除；未部署或发布权重。

证据根`.local/state/oer-quality-persistent-20261013/semantic-field-alignment-01/`：`label-led-writing-regions-root-result03.json`、`label-led-writing-regions-source-review-03/source-summary.json`、`state-method-preparation-01.json`及`report/label-led-regions-result-03/publish-receipt.json`。下方按历史状态读取。

**2026-10-14 R156 当前状态：有界续行与原生标签竞争已完成完整来源复核，局部改善确认；完整质量Goal继续active。** 单次CPU实际1.687秒、exit0、worker已关闭，未使用Job；0模型/GPU调用、0训练更新。完整七页同74写区定位27正确/0错误/47未知，对R155的24正确/1错误/49未知净增3项正确：Address首行修正并补齐2续行。三处Name不再误收Occupation；16个已发射组分区正确、6无锚观察未知，extra错误断言7→0，对应消除4处来源缺陷，不是7个独立缺陷。原同分支48项正确保持。写区状态和值仍各1正确/73未知，57完整语义字段仍全未知；11关系2正确/9未知沿用原证据。局部方法进步门通过，完整来源/正常最终parser/独源泛化未通过，候选整体未采用，Goal继续active。

继续复用已有native标签与实际写行，补独立字段和完整语义的来源证据；多标签整块不能均分成虚构细框，OCR未识别到内容不能证明未填。沿完整七页/57字段/74写区/11关系对照并保持旧正确；同方向连续3次可比实际无来源收益或缺陷减少即停止追加，依据历史换方法，不盲加训练。

默认BF16及必要FP32训练状态保持。本轮复用已闭native119的112记录：111直接像素链合格，19标签块/21词法原子；1个无标签页码源crop与官方原crop一致，中间到prepared的尺寸变换未确立而不准入，不称来源损坏。局部修复不完成Goal；原普通CER≤0.1%、关键零错漏、完整表单/表格及跨页关系、正常最终parser、旧正确与独立来源泛化门不缩。原件/gold/旧失败/fixed05/Drafting/活动服务数据库保持，图纸仅身份路由后排除；未部署或发布模型。

证据根`.local/state/oer-quality-persistent-20261013/semantic-field-alignment-01/`：`label-led-writing-regions-root-result02.json`、`label-led-writing-regions-source-review-02/source-summary.json`、`method-history-r156-review.json`及`report/label-led-regions-result-02/publish-receipt.json`。下方按历史状态读取。

**2026-10-14 R155 当前状态：文字与多通道写区组合已完成完整来源复核；有局部收益，但候选拒绝采用，Goal继续active。** 单次CPU实际1.735秒、exit0、worker已关闭，未使用Job；完整七页，119去重实际支持、16标签组、28子行及6无锚标签。完整来源复核：74写区定位24正确/1错误/49未知；写区状态和值各1正确/73未知，唯一正确为TITLE首行。TITLE续行及整字段状态仍未知，57完整语义字段全未知；11文档关系2正确/9未知，正确者沿用原证据。原同分支48项正确保持。Address截断/漏续行、三处Name误收Occupation；extra判断12正确/7错误/6未知，不能合并为独立来源准确率。方法门未通过，候选拒绝采用；0模型/GPU调用、0训练更新。

先核已保存native识别能否补足Occupation标签，并查Address全通道实际支持是否被过滤；没有标签不能作为续行正证据。固定通用规则后再完整七页对照，不通过gold/页号/固定坐标取答案。

写区标准是完整包含并能区分邻项，不要求pixel-perfect。TITLE已填首行与未填续行应分别保留；本actual续行仍unknown，整字段不冒称filled或mixed。完整原域、普通CER≤0.1%、关键零错漏、正常最终parser、旧正确与独立来源泛化门不缩。原件/gold/旧失败/fixed05/Drafting/活动服务数据库保护，图纸仅身份路由后排除。未部署或发布模型。

证据根`.local/state/oer-quality-persistent-20261013/semantic-field-alignment-01/`：`label-led-writing-regions-root-result.json`、`label-led-writing-regions-source-review-01/source-summary.json`及`report/label-led-regions-result-01/publish-receipt.json`。下方按历史状态读取。

**2026-10-14 R154 当前状态：候选级双图属性实验已闭合，未形成可评分属性；质量Goal继续active。** 单次实际495.328秒、exit0、owned Job已关闭；七页完整库存，其中四页61候选进入双图推理，三页零候选不代表来源没有字段。61/61完整返回，31 stop但非属性协议、30 length；合法属性协议0/61、合法弃权0、可评分写区预测0。Root与不同作者已逐项核对实际输入、图像与返回。57字段/74写区/11关系均保持未评分null，不写0/57或0/74。0训练更新，未采用。

当前base的自定义属性提示方向停止追加，不升token、不扫LR/精度、不盲加步数。下一步复用现有同分支OCR文字、印刷标签和实际版面观察做确定性属性关联；不从gold/页号/固定坐标取答案，缺证保持unknown。普通CER≤0.1%、关键零错漏、完整表格/表单及关系、旧正确保持、正常最终parser、独立复核与独源验证门不缩。日志154轮；旧153轮、501质量指标和九段496训练计算/124更新完整保持。本轮61次推理不增加训练曲线。原件/gold/旧失败/fixed05/Drafting/服务数据库保护，图纸仅身份路由后排除；未部署或发布权重。

证据根`.local/state/oer-quality-persistent-20261013/semantic-field-alignment-01/`：`typed-attribute-root-result.json`、`typed-attribute-method-decision-01.json`、`typed-attribute-fixedbranch-result-independent-review-01/independent-result-review.complete.json`及`report/typed-attribute-result-01/publish-receipt.json`。下方按历史状态读取。

**2026-10-14 R153 当前状态：完整目标加首位置辅助固定对照已保存；新质量Goal保持active，完整解析仍待来源验收。** 16次参数更新/112次完整训练计算。另28/28次teacher评估已核验。匹配完整eval平均loss 2.968685→2.463222，实际下降0.505463，预定门槛0.029687；学习门通过。7/7页出现对象开头（入口诊断），对象起始门通过；后测0/7合法协议；重载已绑定2/7，其中0页合法，另5页未知。适配器候选未采用，来源质量与正常最终parser仍未通过。实际结果已由Root与不同作者分别核对，完整来源质量仍未通过。完整post七页逐token/原图/元数据绑定后均不合法，Root与不同作者独立核对；依据用户新增方法复盘要求，仅主动停止剩余fresh叶进程，原primary/supervisor正常finally闭Job。实际1559.938秒、exit1/incomplete_unknown，属于有意提前结束，原计划未全部执行；fresh已绑定2/7且0页合法，其余5页unknown，不能写fresh0/7或认定适配器加载缺陷。

本轮同原BF16底座及必要FP32状态，LR2e-4/rank8/16更新/完整原目标EOS保持；同hidden增加权重1.0首assistant位置CE，full/aux/combined分列，匹配的teacher eval与逐步训练loss曲线分列。组合loss不与旧完整CE混比，学习门仍只取匹配完整CE；post/fresh仍使用未合并适配器；完整学习门后七页各一token入口仅控制完整长输出成本；未进入完整生成则协议和来源记unobserved，不写0/7。合法协议也不授来源分。只有合法完整输出才做完整七页/57字段/74写区来源核验，11文档关系另列。

日志153轮/2210证据/41卡/501质量指标；完成训练历史为9段、496次训练计算/124次更新，额外teacher计算不混入训练曲线。152旧轮次、八旧训练段与全部旧质量指标和历史点完整保持。用户新增规则已生效：连续3次可比实际实验无来源收益必须停止同方向追加并复盘方法；R145–R152历史已触发，本轮完整post仍0/7，已停止自由JSON同方向盲加训。下一步复用已存native/layout与来源支持的结构规则，补type/state/value实据和正常Java结构消费；不重跑闭合119识别，不从gold复制blank或值。当前仍仅一个已暴露来源家族；完整原域、普通CER≤0.1%、关键零错漏、完整表格/表单及定位关系、旧正确保持、正常最终parser、独审及独源泛化门不缩，Goal未取消或完成。原件/gold/旧失败/fixed05/Drafting/活动服务数据库及已发布模型保持；图纸仅识别路由后排除。

证据根`.local/state/oer-quality-persistent-20261013/semantic-field-alignment-01/`：`first-position-aux-root-result.json`、`first-position-aux-root-actual-tool-receipt.json`、`first-position-aux-root-admission-01.json`及`report/first-position-aux-result-01/publish-receipt.json`。下方按历史状态读取。

**2026-10-14 用户新增方法迭代规则：已按明确要求重建Goal并读回active，质量目标未完成。** 连续3次可比实际实验若没有可复核的完整来源收益或关键缺陷减少，必须停止同方向追加训练/参数扫描，回顾已有输入、输出、错误族和失败轨迹，给出继续/切换/停止依据并实施最小有证据的方法调整。loss下降、首token或JSON合法只算中间信号；以同域完整来源质量、旧正确保持和正常最终parser为主。缺失/超时/未观察保留unknown，不拼分支最佳、不缩分母。

已有R145–R152连续多轮没有可验收完整字段输出，本轮立即触发历史方法复盘，不额外等三轮。当前first-position-aux-01已单次启动，允许同一作业在原2400秒预算内完成完整post/fresh；不因观测等待重启。若仍只改善拟合而无可核验完整输出，停止自由JSON表单监督盲加训，优先比较已有native/布局/专用识别及确定性结构组合等方法；调查或prepare不称已成功。

默认BF16及必要FP32训练状态、全部原件/目标/EOS、旧正确、完整质量门和独立来源泛化标准保持。原件/gold/旧失败/fixed05/Drafting/活动服务数据库保护，图纸仅路由后排除；不部署或发布权重。本次用户主动取消的是旧Goal；新Goal实际证据在`.local/state/oer-quality-persistent-20261013/semantic-field-alignment-01/goal-method-review-20261014.json`。下方旧Goal状态按历史读取。

**2026-10-14 R152 当前状态：首输出三路径实际诊断与不同作者复核已闭，完整解析质量仍未通过，工作继续。** 七页21次实际前向、37.0秒、0新增更新，owned Job已关闭。完整teacher、仅提示词前向和实际generate每页首选token一致，7/7复现R151。生成raw logits与processed scores逐值相同；重载完整teacher CE与R151 post逐页差0。不同作者重放七原图processor及全部目标/EOS、独立复算546字段通过。当前证据支持优先加强首输出位置监督；不宣称生成路径数值完全相等或所有失败已有唯一归因。

R151完整监督损失2.9686845→1.5158027（下降48.94%），训练样本拟合明显改善，不能称来源质量已显著提高。下一轮只准备完整CE加首assistant位置CE的固定对照；同hidden、完整原图/目标/EOS保留，full/aux/combined分列。尚未执行该新训练。完整原域、普通CER≤0.1%、关键零错漏、完整表格/表单及定位跨页、正常最终parser、保旧正确、独立复核与独立来源泛化标准保持，候选不采用。

日志152轮/2183证据/41卡/501质量指标；八段384次训练计算/108次更新及所有旧质量历史保持。R151发布时独审pending按历史保留；其本次复核状态见snapshot.trainingResultReview，本次更正训练loss证据标签28→112；原文件/实际loss不变。原件/gold/旧失败/fixed05/Drafting/活动服务数据库及已发布模型保护，图纸仅识别路由后排除。

原生Goal本轮读回为blocked，非本轮Root设置；目标未取消或完成，实际诊断和下一轮准备继续。真实状态保存在goal-readback-r152.json，不把旧报告active当作当前原生状态。

证据根`.local/state/oer-quality-persistent-20261013/semantic-field-alignment-01/`：`first-token-path-root-result.json`、`first-token-path-independent-result-review.json`、`report/first-token-path-result-01/publish-receipt.json`；R151训练独审如已保存则单独附证。下方按历史状态读取。

**2026-10-14 R151 当前状态：固定完整监督实验已由Root实际核对，不同作者结果复核待完成；质量Goal保持active，完整解析未验收。** 16次参数更新/112次完整训练计算。另28/28次teacher评估已核验。匹配完整eval平均loss 2.968685→1.515803，实际下降1.452882，预定门槛0.029687；学习门通过。0/7页出现对象开头（入口诊断），对象起始门未通过；后测未执行；重载未执行。适配器候选未采用，来源质量与正常最终parser仍未通过。实际结果已由Root核对；不同作者结果复核仍在排队，不能据此授原件质量或采用结论。

本轮同原BF16底座，保留必要FP32 LoRA/梯度/AdamW；固定LR2e-4、rank8、16次更新及原完整目标/EOS，匹配的teacher eval与逐步训练loss曲线分列。相对R150只增加训练长度，post/fresh仍使用未合并适配器；完整学习门后七页各一token入口仅控制完整长输出成本；未进入完整生成则协议和来源记unobserved，不写0/7。合法协议也不授来源分。只有合法完整输出才做完整七页/57字段/74写区来源核验，11文档关系另列。

日志151轮/2171证据/41卡/501质量指标；完成训练历史为8段、384次训练计算/108次更新，额外teacher计算不混入训练曲线。150旧轮次、七旧训练段与全部旧质量指标和历史点完整保持。当前仍仅一个已暴露来源家族；完整原域、普通CER≤0.1%、关键零错漏、完整表格/表单及定位关系、旧正确保持、正常最终parser、独审及独源泛化门不缩，Goal未取消或完成。原件/gold/旧失败/fixed05/Drafting/活动服务数据库及已发布模型保持；图纸仅识别路由后排除。

证据根`.local/state/oer-quality-persistent-20261013/semantic-field-alignment-01/`：`learning-length-root-result.json`、`learning-length-root-actual-tool-receipt.json`、`learning-length-root-admission-01.json`及`report/learning-length-result-01/publish-receipt.json`。下方按历史状态读取。

**2026-10-14 R150 当前状态：固定完整监督实验结果已保存，质量Goal保持active，完整解析未验收。** 4次参数更新/28次完整训练计算。另28/28次teacher评估已核验。匹配完整eval平均loss 2.968685→2.758635，实际下降0.210049，预定门槛0.029687；学习门通过。后测0/7合法协议；重载0/7合法协议。适配器候选未采用，来源质量与正常最终parser仍未通过。

本轮同原BF16底座，保留必要FP32 LoRA/梯度/AdamW；固定LR2e-4、rank8及原完整目标/EOS，匹配的teacher eval与逐步训练loss曲线分列。post/fresh使用未合并适配器，与R147 merged整体差异不全部归因LR；原始未预填任务生成与R149 metadata诊断不混分母，合法协议也不授来源分。只有合法完整输出才做完整七页/57字段/74写区来源核验，11文档关系另列。

日志150轮/2152证据/41卡/501质量指标；完成训练历史为7段、272次训练计算/92次更新，额外teacher计算不混入训练曲线。149旧轮次、六旧训练段与全部旧质量指标和历史点完整保持。当前仍仅一个已暴露来源家族；完整原域、普通CER≤0.1%、关键零错漏、完整表格/表单及定位关系、旧正确保持、正常最终parser、独审及独源泛化门不缩，Goal未取消或完成。原件/gold/旧失败/fixed05/Drafting/活动服务数据库及已发布模型保持；图纸仅识别路由后排除。

证据根`.local/state/oer-quality-persistent-20261013/semantic-field-alignment-01/`：`learning-probe-root-result.json`、`learning-probe-independent-result-review.json`、`learning-probe-root-admission-02.json`及`report/learning-probe-result-01/publish-receipt.json`。下方按历史状态读取。

**2026-10-14 R149 当前状态：metadata预填诊断已按预算闭合，完整解析质量仍未通过，Goal保持active。** 单次作业实际1200.188秒外部预算耗尽，owned Job已关闭；6页完整returned/continuation/composite逐项绑定，已观察0/6合法协议（2stop/4length），apl3无完整返回保持unknown，全七页protocol计数null，不写0/7。Root与不同作者均已核原prefix、metadata增量/mask、双EOS及总5500额度；raw不repair，source grader调用0，原七页57字段/74写区与11文档关系质量仍unknown/unscored。尺寸数字循环与OCR/叙述续写仅说明本固定预填没有解决已观察页面，不归因为未经证实的BPE故障，也不宣称模型已学会未预填任务。

默认BF16及必要FP32训练状态按用户确认保持。下一项固定完整监督实验已做CPU准备及独立准入：仍4更新/28训练计算，增加匹配的两次pre/两次post全7页teacher测量（额外28forward）；无学习信号则保存adapter/梯度/优化器证据并停止生成，未观察协议/来源记unknown；有信号才做post7/fresh7。实际模型/资源准入和真实训练另行记录，CPU检查不授原件质量。

日志149轮/2133证据/41卡/501质量指标；本轮0训练更新，六段244样本计算/88更新和全部旧质量历史整对象保持。完整范围、普通CER≤0.1%、关键零错漏、完整表格表单关系、旧正确保持、正常最终parser、独审及独立来源泛化门不变，候选不采用。证据根`.local/state/oer-quality-persistent-20261013/semantic-field-alignment-01/`：`metadata-prefill-root-result.json`、`metadata-prefill-independent-result-review.json`、`precision-decision-20261014.json`及`report/metadata-result-01/publish-receipt.json`。下方按历史状态读取。

**2026-10-14 用户确认精度策略：后续默认 BF16（16位），质量优先。** 大模型底座原已BF16；R148仅为同BF16 base上的未合并FP32 LoRA对照，并非全模型FP32/BF16比较。R147 merged与R148对照均0/7合法form，目前无已证实质量收益，不再无依据重复FP32精度对照。训练的FP32 LoRA、梯度、AdamW状态及现有FP32 loss保留，不能将小更新提前舍入；BF16不自动替换成FP16。已封版metadata-prefill诊断仍按原BF16 base+FP32 adapter完成一次，保持仅预填metadata一个变量；后续只有具体质量证据指向精度才重开固定对照。尚未证明全来源精度等价，也未测得可比速度提升或整卡显存减半；全部原件质量门与Goal未完成状态保持。决策证据：`.local/state/oer-quality-persistent-20261013/semantic-field-alignment-01/precision-decision-20261014.json`。

**2026-10-14 13:11 Goal状态校正：原生质量目标当前active，未达标且未取消或完成。** 最终get_goal读回空记录，区别于本轮开头的blocked快照；本轮没有调用取消/complete。依用户此前明确要求重新挂回同等质量门，create_goal成功并再次读回active；实际记录见`.local/state/oer-quality-persistent-20261013/semantic-field-alignment-01/goal-restored-20261014.json`。后续首先用不含语义gold、仅调用方已知metadata的固定诊断区分协议起始失败与字段可学习性，再依据真实学习信号决定固定监督实验；独立来源和正常最终parser等原质量门不变。R147/R148实际结果保持：4训练更新/28完整计算，导出重载已过；merged及未合并FP32对照均0/7合法form，候选不采用。下方blocked为空记录前的历史状态，不能当作当前Goal状态；训练与质量历史均未重写。

**2026-10-14 R148 当前状态：本轮训练与未合并适配器对照均已闭合，完整字段质量仍未通过。** R147实际4更新/28完整计算、导出及post7/fresh7逐token一致；完整训练目标、原图、EOS与资源预算保持，峰值Torch allocated约3.28GiB。四轮均loss2.9686845→2.9703333未见下降，baseline/post/fresh合法字段协议均0/7，不称残差收敛或质量提升。

R148原始BF16 base+保存FP32 adapter固定对照已实际exit0、859.781秒、7/7完整generate、0新增更新，owned Job已关闭。实际worker核336个FP32 A/B与保存值逐值相等、168层enabled/unmerged；其他参数BF16，完整七页prompt/prefix/mask/metadata/seed/解码保持。不同作者复核原base全部11文件与code/adapter pins、保存336 tensor及完整runtime、7页实际returned前缀/后缀绑定。相对merged有5/7页完整token改变，aoa3/apl3保持；合法form仍0/7（4stop/3length），与Root重算一致。FP32保留改变了行为，但单独改变合并方式未改善本固定字段任务；不将微小delta的BF16舍入现象独自解释为质量失败原因。不调用source grader，不授JSON CER或完整字段来源正确分。

当前仍仅一个已暴露同源家族；完整字段类型/状态/值/owner、精确印刷定位、跨页关系、正常最终parser、普通CER≤0.1%、关键零错漏、旧正确保持与独立来源泛化继续未通过。候选不采用，线上fixed05/Drafting/数据库/服务及已发布模型保持；原件/gold/旧失败保留，图纸仅识别身份后排除。质量Goal未取消或完成，原生API状态仍blocked；本轮有界模型进程均已关闭，后续先分清协议起始与字段任务可学习性，再据可观察信号安排固定监督实验，验收门不缩。

日志已更新148轮/2122证据/41卡/501质量指标；六段已完成训练244次样本计算/88参数更新，R148是零更新推理诊断，不增加训练曲线。旧147轮、全部旧质量历史与六段训练历史整对象保持。证据根`.local/state/oer-quality-persistent-20261013/semantic-field-alignment-01/`：`train-03-root-result.json`、`train-03-independent-result-review.json`、`adapter-control-root-result.json`、`adapter-control-independent-result-review.json`、`train-03-merged-cpu-audit.json`与`report/adapter-result-01/publish-receipt.json`。下方R147及更早文字按历史状态读取。

**2026-10-14 R147 当前执行：完整字段训练与导出重载已完成，字段协议仍未改善。** 用户释放显存后先后保留两次OOM：各0更新，第二次已过第一页backward；不计入完成训练曲线。最小修复仅为完整assistant CE按256-token checkpoint计算，以及完整训练forward/backward固定cuDNN-only，排除本机无Flash且GQA默认math路径；原图、全部目标+EOS、每sample平均loss、LoRA目标与rank8/LR2e-5、4更新/28计算及9GiB allocator预算保持。CPU数学/梯度5项与真实tiny多模态LoRA接缝1项通过，旧契约22项通过；kernel校准不授原件质量。

实际train-03终态exit0、1015.953秒，4参数更新/28完整计算、28 backward返回与4×336 finite梯度记录；完整HF导出，post7/fresh7完整token逐页一致。Torch峰值allocated3,526,574,080B、reserved5,437,915,136B，非整卡峰值。baseline/post/fresh合法form均0/7（各4stop/3length）；四轮均loss2.9686845/2.9689462/2.9687052/2.9703333，没有下降，不能称收敛或质量提升。独审已核完整prefix/实际returned IDs、11导出文件与真实权重hash。仅168目标tensor实际改变；全部513非adapter tensor与共享embedding/视觉权重保持。CPU重建确认97.825%微小delta合并BF16后回原值，此现象不单独解释质量结果。

当前正做一次原始BF16 base+保存FP32 adapter的完整七页未merge对照，0新增训练，固定prompt/metadata/prefix/seed/5500输出和8192context，只隔离合并精度变量。当前候选不采用；当前仍仅一个已暴露来源家族，完整字段/跨页关系、正常最终parser、普通CER≤0.1%、关键零错漏、旧正确保持与独立泛化门均不缩。质量目标未完成或取消；原生Goal当前blocked，本地工作按用户继续授权推进。日志147轮/2117证据/41卡/501质量指标，六段244训练计算/88参数更新；所有旧质量点和五段历史训练保持。

实际证据：`.local/state/oer-quality-persistent-20261013/semantic-field-alignment-01/train-03-root-result.json`、`train-03-independent-result-review.json`、`train-03-merged-cpu-audit.json`及`report/training-complete-01/publish-receipt.json`。未合并对照计划为`adapter-control-prepare-01/adapter-control-plan.json`，实际尚未终态。原件/gold/旧失败/fixed05/Drafting/活动服务数据库与已发布权重保持；图纸只识别身份后排除。下方内容按历史状态读取。

**2026-10-14 11:50 执行状态：完整语义目标准备与基线已闭合，小规模训练等待显存。** 七页57字段/74填写子区仅接受开发兼容性监督；真实processor最长6623/8192 tokens。实际新基线7/7请求完成、4stop/3length，合法form协议0/7，不授完整字段/CER分。固定4更新/28完整样本计算计划已准备，Windows真实审计边界已修正；当前显存空闲2095MiB低于9728MiB准入，训练未启动，其他模型与fixed05保持运行。日志146轮/2099证据/41卡/501指标，216计算/84更新及原质量历史保持。原生Goal实际快照blocked，质量目标未取消或标为完成。证据：`.local/state/oer-quality-persistent-20261013/semantic-field-alignment-01/train-admission-01.json`、`baseline-result-readback.json`及`report/resource-state-01/publish-receipt.json`。

## 2026-10-14 方法调整：先对齐完整字段语义，再决定训练

用户已确认停止无收益依据的参数扫描，转为完整来源语义监督及有明确成败条件的对照。新增 `form` 任务沿用现有 dataset 与完整 target+EOS encoder，表达字段类型、可见填写状态、原文值、owner、重复出现和页内关系；TITLE 的已填首行与未填续行分开保留。`writingBbox` 仅为填写区域包络，不冒称完整印刷字段框；11条文档来源关系单独保留，跨页/条件关系最终输出仍须验收。

逐非白像素整组件唯一归属不属于原最终定位标准，不再作为语义监督的先决条件。扫描灰底/压缩晕边不能直接解释为填写内容；空白状态仍须完整原件上下文的正面来源复核，不能由OCR缺字、空mask或白窗推断。结构validator与协议合法输出均不授原件准确率，JSON字符差异不作为普通正文CER。

7页57字段/74填写子区的语义候选已不同作者来源复核，仅接受 `compatibility_only`。训练清单绑定原PDF、物理页、实际图像、逐页target及独审；仅完整原页可进入此任务，未知目标拒绝，独审文件同样排除2d/2e。现有材料属一个已暴露来源家族，独立同任务train/dev和blind均未建立，不能称质量训练或泛化。证据入口：`.local/state/oer-quality-persistent-20261013/semantic-field-alignment-01/`；候选与独审在 `semantic-field-targets-01/`。

最终范围、普通CER≤0.1%、关键零错漏、完整表格/表单与关系、正常最终parser、旧正确保持、独审及泛化门不变。下方R145及更早段落为历史状态；质量目标未完成，不以准备、编码或运行成功关闭。

# OER 已确认范围与执行规则

**2026-10-14 R145 当前状态：双方向 OCR 已完成完整来源评分，存在旧正确回退而拒绝采用；完整字段角色实验 0/7 合法输出，整体解析质量仍未合格，Goal 保持 active。** 日志已发布145轮／2083证据／41文档卡／501指标；旧144轮、2051证据与全部501指标整对象及历史点保持。本轮来源对照只登记完整字面诊断，没有新增正式质量metric或历史评分点。五段216次样本计算／84参数更新／epoch=null与原最终验收门保持。

Root单次双方向actual03已完成7原页＋7同源180°对照，共14/14页、91.066秒、errors=[]；完整14 PNG和734实际C0/C180裁图、367检测记录及285真实page/list/session调用闭合已独立复核。52旧whole payload共10533071 bytes及963 master pins保持。旧failed actual01/02、v3保存审计失败全部保留，fresh v4仅修库存生命周期投影，未放宽像素/tuple/过滤/来源标准；native C构造精确次数仍unknown。

全14页来源视觉完成后，Root单次原字节scorer核177冻结来源参考的354方向判断。原图字面诊断：AoA82/127、APL上下文26/31、printed marker15/19；同源180°对照分别94/127、28/31、18/19。原图比old2400 AoA77/127有新增正确，也有旧正确回退；全部旧通道比较6条回退记录对应4个distinct来源，15个旧合法180°正确见证保持。对最近original-new099新增回退仅aoa4-line-03的(b)→(9)一项；其余三项相对更早old2000构成回退，不能称四项最新新增故障。Occupation标签保持但额外点线导致字面非exact，不称标签漏失。regressionGate=false、candidateAdopted=false；不同分支不拼最佳，同源旋转不是泛化，字面诊断不是CER或完整glyph覆盖。旧normal APL19/19原产物保留，新候选原图替换会损4项、control替换会损1项，故不替换。

Root单次完整七页字段角色actual02已完成7请求/7generate、277.734秒，合法新角色协议0/7：前五页虽正常stop，输出为数组/LaTeX/正文而非Page协议；后两页4096token到length且无EOS，保持拒绝，不repair、不接Java、不调用来源grader。输出完整前缀与2700输入长度已保存，但实际input_ids未保存，输入张量独立一致性保持unknown。结论仅限本固定query、原BF16 adapter和token预算，不推广成模型全部JSON能力不支持。actual01重复环境keyword的启动失败及两行最小修复/AST回归独审保留。

下一完整七页方案已prepare-only终封，沿现有官方Layout→全部实际blocks→Text/Table/Formula任务；七页完整layout库存先齐，recognizable全集超过256则整段content不开始，不截前N冒称完成。不同作者exact审查随后复现三个阻断：table内text过滤被误记caption删除、generate前没有逐项完整raw写入预留、无EOS布局仍可启动content。当前prepare01拒绝执行、实际native调用0；fresh02只修这三处并重新准入，不改已封版本。该路径尚未取得实际来源结果。合同内image/chart按块保留unknown，不将其冒称图纸排出原域；已确认drawing文件仍仅身份识别后整件排除。

AoA完整38 typed／37未填／11关系／55owner及APL19完整状态／3 typed组最终域仍未通过；R142同分支局部结构、owner和关系成果保持，完整normal最终parser、普通CER≤0.1%、关键零错漏、旧正确回归、独立复核、全源与泛化门不缩。本轮训练更新／权重发布／生产部署0，原件、gold、历史失败、fixed05、Drafting、活动数据库/服务及已发布模型保持。

来源根目录.local/state/oer-quality-persistent-20261013/：R145报告report-update-19/report-update-receipt.json；完整字面对照assessment-independent/dual-orientation-full14-source-review-score-01/complete-source-comparison.json；来源视觉final assessment-independent/dual-orientation-full14-source-visual-prepare-01/final-paths.json；Root完整源评回读assessment-independent/quality-root-next-execution-readback-01/full14-complete-source-score-root-readback.json；role独审assessment-independent/full-form-role-actual02-result-review-01/final-paths.json；native拒绝准入assessment-independent/full-native-seven-execution-review-01/final-paths.json。四文档完整旧字节及本次Root一致回读存于quality-current-doc-sync-20261014-09/。下方R144及更早文字为历史快照，不覆盖本条。


**2026-10-14 R144 当前状态：有限诊断与实际导入失败均已独立复核，完整解析质量仍未合格，Goal 保持 active。** 日志已发布144轮／2051证据／41文档卡／501指标；本轮仅新增24个核心权威及完整目录catalog，来源评分／质量metric或历史评分点新增0。这些证据是库存，不是24个独立来源。旧143轮、2027证据顺序与值、全部501 metric整对象及全部历史点、五段216次样本计算／84参数更新／epoch=null、原验收标准保持；R142同分支局部结构／owner／关系成果不变。

Root单次import-only诊断在第四阶段隔离实际ocr_runtime.py:165表达式，首次socket.gethostname动作前拒绝；前三阶段返回。不同作者已核完整首栈和固定源码。它证明固定表达式可复现旧守卫拒绝，不补写旧actual01未记录的准确phase／event／stack、source decode或Session创建数；这些旧缺证仍unknown。

fresh03仅允许空参数的本机hostname元数据读取并记录动作前phase／stack。不同作者exact准入后，Root唯一实际actual02正常worker exit1，supervisor9.823秒、非观测超时／非watchdog终止。完整14输入decode尝试14、验证返回14；Torch／ORT import已返回，RapidOCR模块导入失败；Session wrapper构造尝试、initialization helper尝试、helper返回带Session对象分别观测0，精确native C构造数仍unknown。全部page／detector-list／classifier-list／recognizer-list／stage-session／candidate记录0，完成OCR页0，未评分。

actual02首拒绝有49事件中的完整84frame栈：RapidOCR→download_file→requests→urllib3 HAS_IPV6／_has_ipv6→socket.__new__，phase为model_engine_initialization，socket创建动作前已拒，后续bind未到；参数实际值没记录，不声称发生HTTP下载。不同作者保存18份实际源码完整快照，核106actualfiles、52完整旧payload共10533071 bytes、219masterpins保持。原失败和初版独审行索引断言错误都保留；v2只修行索引，未重跑producer或source grader。

完整14页来源复核准备02已终封，但不对failed actual02评分。正常最终caller只读调查确认Java DocumentParser→server.py:/ocr→OcrResult→ocrBlocks当前只text／lines，未连接MinerU表单扩展，扫描form状态尚无最终返回。完整七页字段角色能力与严格同帧支持归属正在prepare-only；候选代码／synthetic反例不等于原件正确或normal最终接缝已落地。AoA完整38 typed／37未填／11关系／55owner及APL19完整状态／3 typed组、blank／value、正常最终parser、普通CER≤0.1%、关键零错漏、旧正确回归及全源／泛化门不缩。

后续离线兼容方案保socket创建／bind／connect／DNS／额外进程禁令，只考虑在已安装guard内临时跳过导入IPv6探测并finally恢复；skip不等于机器IPv6实测False。fresh04当前未获执行准入：不同作者stdlib并发witness证明另一活跃Python线程可观察到临时全局False，需先补已有主线程／无其它Python线程前置并fresh封版。这是软件反例，不是actual03失败；尚未执行actual03，也不自动扩大socket例外。

原件、gold、历史失败、fixed05、Drafting、活动数据库／服务及已发布模型保护。本轮训练更新／权重发布／生产部署0，整体采用false。来源根目录.local/state/oer-quality-persistent-20261013/：R144报告report-update-18/report-update-receipt.json；actual02两terminal及Root真实工具收据；独立失败assessment-independent/dual-orientation-actual02-failure-review-01/final-paths.json；Root失败回读assessment-independent/dual-orientation-root-execution-readback-02/；import诊断独立result-review-01与Root-result-readback-01；正常caller调查assessment-independent/full-typed-normal-parser-seam-investigation-01/；source prepared assessment-independent/dual-orientation-full14-source-review-prepare-02/；当前并发witness在assessment-independent/dual-orientation-execution-review-03/。四入口原全部字节备份及Root历史／501指标／训练／HTML一致回读存于quality-current-doc-sync-20261014-08/。下方R143及更早文字按历史阶段读取，不覆盖本条。

**2026-10-14 R143 当前状态：双方向识别唯一实际启动在首次页面预留前失败，未产生新解析质量成绩，Goal 保持 active。** 日志已发布143轮／2027证据／41文档卡／501指标；本轮新增88证据、质量metric或评分点0。旧142轮、1939证据顺序与值、全部501 metric整对象及全部历史点、五段216次样本计算／84参数更新／epoch=null、原验收标准保持；R142局部来源结构收益保留，不由本轮未完成候选重写。

Root按不同作者exact准入单次实际启动Hard14（完整原七页＋七页同源180对照），actual01已正常exit1并终态incomplete_unknown，非观测超时、非watchdog终止。supervisor约1.956秒；0完成页，全部记录到的page／detector-list／classifier-list／recognizer-list／session／candidate尝试为0，52完整旧payload副本、原201pins保持。错误为Worker forbids network and extra processes。未重跑该producer或source grader，新source分0、整体未采用；软件反例通过和source参考准备不算原件质量。

失败发生首次page reservation之前；worker在此之前有完整control图像验证、runtime导入及Session创建路径，原终态未记录准确phase／event／stack。因此source decode数和model Session创建数保持null／unknown，不能由0记录推理次数推断为0。静态强候选为ocr_runtime配方中的platform.platform()经platform.uname/_node调用socket.gethostname，被全socket.*守卫拒绝；尚未以actual01调用栈证明实际首触发，不能写成已确认归因。下一fresh有界import-only诊断捕获首个事件和栈，不打开原件、不装载权重或推理；本条不预报其成功，也不盲放宽网络／进程守卫。

完整来源复核准备已终封：原177文字参考行（AoA127／APL31上下文／APL19marker）、旧21完整调用、全部selected／rejected／漏检及旧正确范围保留；官方最终过滤省略空word_results的审查器投影已在fresh v2匹配，旧v1和全部反例／失败保留，未改producer或源标准、未执行本轮source评分。AoA38完整typed／37未填／11关系／55owner及APL19状态／3完整typed组原域保持，blank／value／最终normal／CER／全源及泛化继续未过。

Root完整saved-output共因审计覆盖92 page branches／588 field instances，当前producer确实统一发射fieldState／printedBlank／storedValue unknown、residual ink语义未归属；这只是库存和发射缺口，不是588个独立来源错误或准确率。后续需要在正常最终parser中实现并源核实际字段类型／状态／值证据，不复制gold blank、不改grader追认通过。方向文字改善不能自动授完整表单分。

最终普通CER≤0.1%、关键零错漏、完整表单与来源关系、正常最终parser、旧正确回归、独立复核和全源／泛化门保持。原件、gold、历史失败、fixed05、Drafting、活动数据库／服务及已发布模型保护；本轮训练更新／权重发布／生产部署0。

来源根目录.local/state/oer-quality-persistent-20261013/：R143报告report-update-17/report-update-receipt.json；actual01 terminal.json、payloads/terminal.json及root-actual-tool-receipt.json；Root失败回读assessment-independent/dual-orientation-root-execution-readback-01/failed-actual-root-readback.json；不同作者失败回读assessment-independent/dual-orientation-import-failure-review-01/failed-actual-independent-readback.json；完整源评prepared assessment-independent/dual-orientation-full14-source-review-prepare-01/complete-final-paths.json；typed发射共因assessment-independent/full-typed-state-next-cause-root-01/final-paths.json。四文档完整旧字节及Root独立历史／501指标／训练／HTML回读收据存于quality-current-doc-sync-20261014-07/。下方R142及更早文字按历史阶段读取，不覆盖本条当前状态。

**2026-10-14 R142 当前状态：完整七页打印行与边界修订已完成来源复核，局部结构／owner／关系改善且保旧正确，整体质量 Goal 保持 active。** 日志已发布142轮／1939证据／41文档卡／501指标。本轮新增249证据、metric对象0；原20个完整AoA分支的三个来源域各追加一个R142点，共60个同域点。旧141轮、1690证据顺序与值、441旧metric整对象、另60个R141指标的ID／分母／全部旧点及旧来源数值保持，scope／note／evidence仅追加；旧C/I/U明确为R141历史快照。

Root一次实际完成7页adaptation／2整件projection，9.281秒、24whole／92page branches、588 field instances，保全93完整输入副本；不同作者全7原图和49 distinct全页overlay来源复核并终封222产物、1854 immutable pins，Root逐项回读。最终域仅以form-row-statement-full7-source-review-01/final-source-domain-review.json及其完整矩阵为准，执行库存和软件断言不当作准确率。逐3680个重复domain记录核232个旧correct保持、定义不变、丢失0；232不是独立来源数。partialSourceDomainRegressionGate=true，整体质量／泛化／采用仍false。

同完整continuous分支原分母比较：2000 wholeOCR字段来源结构12正确／3错误／23unknown→18／0／20（38项），owner14→25（55项），完整关系1→2（11项）；2400 wholeOCR结构15／2／21→18／0／20、owner19→23、关系1保持。normal使用同whole variant的唯一contained实际OCR边界cue，方法明确为normal_with_same_variant_wholeOCR_boundary_cues；两variant各自continuous结构6／1／31→7／0／31、owner7→9、关系2保持，旧pure normal历史含义和产物不改。不同分支不拼最佳，不合成总体准确率；2000五channel新增关系记录只对应一个distinct完整来源关系。

AoA完整typed fields38／unfilled37、APL完整typed states19／typed groups3仍每分支全部unknown；复用APL来源组结构3/3不算新grammar收益。旧normal APL19/19、物理33完整／22局部／0未观察及union35诊断保持。四条初评C→U因人工额外要求producer selected状态，旧新bbox／target／parent／邻项实际未变；不同作者按原完整包含且能区分邻项的来源标准视觉纠正，初评、回退账、schema失败和修订均原字节保留，不冒称生产回退或改producer状态。

方向分类误转共因已只读定位；下一proposal使用同一实际detector crop的0／180完整识别对照与固定模型分数选择／abstain规则，必须fresh observer分开记录原classifier选择和实际输入。旧数据只有C0像素SHA没有完整像素，不能从bbox重建冒称同crop；单一全局cls threshold无可行区间，停止盲扫。下一候选目前仅proposal／不同作者静态准入，尚未实现、原件decode或模型调用；Hard14完整页预算须fresh exact计划与独审后Root单次执行，合法180旧正确回退即拒绝。模型分数不是来源正确率。

最终普通CER≤0.1%、关键零错漏、完整表单与来源关系、正常最终parser、旧正确回归、独立复核和全源／泛化门保持。五段216样本计算／84参数更新／epoch=null保持，loss下降只说明训练样本拟合。此次saved-input修订OCR／render／模型／GPU／训练更新／生产部署0；原件、gold、历史失败、fixed05、Drafting、活动数据库／服务及已发布模型保护。

来源根目录.local/state/oer-quality-persistent-20261013/：R142正式报告report-update-16/report-update-receipt.json；追加账report-update-16/metric-metadata-append-ledger.R142.json；最终源评assessment-independent/form-row-statement-full7-source-review-01/final-paths.json与final-source-domain-review.json；Root全源回读assessment-independent/form-row-statement-root-actual-readback-01/root-full-source-final-authority-readback.json；方向proposal assessment-independent/dual-orientation-interface-proposal-01/complete-final-paths.json。四文档完整旧字节及Root独立历史／60追加点／训练／HTML回读收据存于quality-current-doc-sync-20261014-06/。下方R141及更早文字按历史阶段读取，不覆盖本条当前状态。

**2026-10-14 R141 当前状态：完整七页 grammar 来源复核已结束，确认部分字段结构／owner／关系，整体解析质量 Goal 保持 active。** 日志已发布141轮／1690证据／41文档卡／501指标。旧140轮、1561证据、全部441旧指标及其历史点、五段216次训练计算／84次参数更新保持；本轮129新增证据，60个首次来源结构评分点按20个完整AoA分支的三个独立域登记，没有编造旧0基线或跨分支拼最佳。

Root已一次实际完成7页adaptation／2整件projection，保全75完整输入副本；不同作者全7页、24个whole branches／92个page branches来源复核并终封106产物、1568 frozen pins，Root逐项回读。最终来源判断仅以final-source-domain-review.json及其完整分支矩阵为准；初版source checker、初次误判、reconciliation修订证据全部原字节保留，未重跑producer或旧checker。588 field instances和软件断言只是库存／软件检查。

完整字段来源结构域按38项、owner按55项、关系按11项逐完整分支评分。以2400 wholeOCR／continuous完整分支为例：字段结构15正确／2错误／21unknown；owner19正确／36unknown；关系1正确／10unknown。normal每完整物理通道的关系域为2正确／9unknown，含完整a→b→c→d（跨页b→c）和独立Employer。上述局部来源结构与AoA完整typed fields38／unfilled37分开，后两域每分支仍全部unknown；APL完整typed states19／typed groups3仍unknown，复用的APLGroupSourceStructure3/3不记新grammar收益。保旧normal APL19/19、物理33完整／22局部／0未观察及union35诊断和全部旧正确输出。

完整原件视觉复核纠正了19个重复branch的初次字段结构判断：部分范围包含目标同时跨入完整OR或下一witness引导语，按原完整包含且能区分邻项的标准拒绝；不是19个独立来源错误，也不因subpixel包络或pixel-perfect判失败。共享原因已定位为同行prefix与SIGNED／EXECUTED被分开处理、OR／所选parent关闭遗漏、normal粗全文块与field-local定位混用。下一fresh候选同时修这三个接缝，竞争／缺证保持unknown；same-source／page／frame／whole variant的唯一contained实际OCR角色cue可统一用于normal边界，须保全全部匹配竞争并显式标记方法。尚未执行下一候选或预授收益。

最终普通CER≤0.1%、关键零错漏、完整表单与来源关系、正常最终parser、旧正确回归、独立复核和全源／泛化门保持，整体采用仍false。页首loss下降只说明训练样本拟合改善；216是样本计算数、84是参数更新数，不称216个epoch。新模型／OCR／GPU／训练更新／生产部署0，原件、gold、历史失败、fixed05、Drafting、活动数据库／服务和已发布模型保护。

来源根目录为.local/state/oer-quality-persistent-20261013/：R141正式报告report-update-15/report-update-receipt.json；权威聚合assessment-independent/form-grammar-full7-source-review-01/final-paths.json；最终域assessment-independent/form-grammar-source-domain-reconciliation-01/final-source-domain-review.json；Root精确回读assessment-independent/form-grammar-root-source-contract-review-01/root-final-authority-readback.json；三个接缝诊断assessment-independent/form-grammar-actual-rule-diagnostic-01/shared-cause-final-paths.json。四文档完整旧字节及Root独立140轮／1561证据／441旧指标／60新分支来源点／训练／HTML回读收据存于quality-current-doc-sync-20261014-05/。下方R140及更早文字按历史阶段读取，不覆盖本条当前状态。

**2026-10-14 R140 当前状态：完整七页填写区域来源复核已结束，候选不采用，整体质量 Goal 保持 active。** 日志已发布140轮／1561证据／41文档卡／441指标；本轮新增75证据、质量指标或评分点0。旧139轮、1486证据的顺序及内容、全部旧指标与历史点、五段216次训练计算／84次参数更新保持。下方R139“写区来源复核正在进行”等文字为旧阶段快照，本条为当前状态。

Root已实际完成完整7页、两套旧whole variants的7次CPU填写区域投影，58完整输入副本保持。不同作者随后完成全页RGB atlas／全部候选和anchor incidence／完整语义来源复核，最终1406 immutable pins和36产物封口，Root实际逐项回读产物bytes／SHA。墨迹和组件库存、执行成功与软件断言不当作原件准确率。

完整域每whole variant保持AoA38字段／37未填／11关系、APL19完整状态／3组及55语义owner；两套共326项仍unknown，新增typed质量正确0。完整大区域会跨AoA的OR签署分支或Contractor／Employer；APL全部38个窄marker-parent候选漏其已有右侧writing观察。候选拒因可重叠，仅作诊断，不当错误总数。原物理33完整／22局部／0未观察及union35诊断、旧normal APL19/19和全部旧正确输出保持。

两原PDF完整七页的原生内容与既有Pdfium实际render／RGB身份链已核：没有可复用text／font／glyph／annotation／AcroForm，正文由228次image draw及APL3另3个graphics Form白色patch构成；这些graphics Form不是表单字段。该原生补充路线停止，不把空native层当作未填写证明。下一候选沿完整normal＋whole OCR实际文字、编号、标题和OR构造可选择的字段区域与parent关系；软件控制和执行准入不预授原件分。

定位仍按原标准“框完整包含目标并可区分相邻范围，无须像素级全等”，不新增pixel-perfect最终门。blank／value和打印／填写残墨缺证保持unknown，但与已证明的独立结构域分别判断。最终普通CER≤0.1%、关键零错漏、完整表单与来源关系、正常最终parser、旧正确回归、独立复核及全源／泛化门保持。loss下降仅说明训练样本拟合，216不称epoch。

来源均在本地.local/state/oer-quality-persistent-20261013/：R140正式报告report-update-14/report-update-receipt.json；完整写区来源assessment-independent/writing-region-full7-source-review-01/final-paths.json；Root精确回读writing-region-root-source-readback-01/root-final-readback.json；原生缺证assessment-independent/full-writing-next-cause-01/native-final-paths.json。本次四文档完整旧字节及Root独立历史前缀／HTML数据回读收据存于quality-current-doc-sync-20261014-04/。原件、gold、历史失败、fixed05、Drafting、活动数据库／服务和已发布模型保护；本轮未更新权重或部署。

**2026-10-14 R139 当前状态：方向阈值完整来源复核已结束，候选拒绝采用，整体质量 Goal 保持 active。** 已发布139轮／1486证据／41文档卡／441指标；本轮新增64证据、质量指标或评分点0，旧138轮、1422证据、全部指标与历史点及五段216次训练计算／84次参数更新完整保持。下方R138阈值待执行说明是旧阶段记录，本条为当前状态。

2400 recipe单变量 Cls.cls_thresh .9→.99 的Hard21 CPU整页调用已全部实际结束（21／21、61.782536秒、errors=[]）；完整7原图与两套完整180度同源控制已独立全域来源封口。原图同127行raw79、retained78（caret ^被below_text_score删除）只作字面诊断，不称最终准确率或CER。倒置控制产生15个distinct旧正确retained回退；23个分类gate变化不当作23错误。抑制全部3个源证误转需要有效float32阈值t≥0.9517964124679565，保住已见合法纠正需要t<0.9004489183425903，单一全局标量区间为空，停止仅阈值盲扫。regressionGate=false、noadopt、新typed质量通过0；旧normal APL19/19及所有旧正确输出保持。

完整字段／空态／关系门继续保持原分母：AoA38／37／11、APL完整19状态／3组及55语义owner全部unknown；物理33完整／22局部／0未观察和union35诊断保持。五段loss下降只证明训练样本拟合改善，不能读成解析错误百分比或全范围收敛；216不是216个epoch。最终普通CER≤0.1%、关键零错漏、完整表单及来源关系、正常最终流程、旧正确回归、独审与全源／泛化门不放宽。

下一轮填写区域分析已完成不同作者执行准入，并由Root一次实际回放完整7页、每页两套旧whole variants（不混入新099）：7次CPU投影、19.125秒、7完整产物、58完整输入副本、errors=[]、所有输入pins保持；OCR／模型／GPU／训练更新0。整页nonwhite RGB／8连通atlas、完整墨迹带候选、整组件跨界与未归属墨迹均只作观察，printed bounds／glyph／blank／field／semantic owner继续unknown；不同作者完整来源复核正在进行，不能由产物成功提分。

来源均在本地 .local/state/oer-quality-persistent-20261013/：R139正式报告report-update-13/report-update-receipt.json；分类全源assessment-independent/classifier-threshold-full7-source-review-01/final-paths.json；填写区域准入assessment-independent/writing-region-execution-review-01/final-paths.json及实际writing-region-actual-01/terminal.json、root-actual-tool-receipt.json。本次四文档完整旧字节、Root独立R139前缀回读和同步收据存于quality-current-doc-sync-20261014-03/。原件、gold、历史失败、fixed05、Drafting、活动数据库／服务和已发布模型保护；未发布权重或部署。

**2026-10-14 R138 当前状态：完整字段归属独审已结束，整体质量 Goal 保持 active。** 日志已发布138轮／1422证据／41文档卡／441指标；本轮新增质量指标或评分点0，旧137轮、1375证据、全部指标与历史点及五段216次计算／84次参数更新保持。下方R137“owner独审正在闭合”等文字是旧阶段记录，本条为当前状态。

完整七页、两套 whole OCR variant 的字段归属回放已由不同作者完成全域原件复核并封口：AoA完整字段38／未填37／关系11及55引导线语义owner，APL完整状态19／完整组3，全部仍unknown；每套候选新增正确通过0，不建议质量采用。完整填写区域、glyph归属和parent/group范围缺证；不能将白像素、编号、几何边或物理33/55及union35/55替代完整语义通过。14次CPU保存输入投影不含OCR、模型或权重更新；首次PNG插件audit启动失败保留。来源封口1164 immutable pins保持，原normal APL19/19及所有旧正确输出不改。

下一轮仅准备全7页方向分类阈值单变量消融：2400 recipe保持，Cls.cls_thresh .9→.99；原图新阈值7页、完整180度派生图旧／新阈值各7页，Hard21 CPU整页调用、不重试、不逐字段选择、不读gold、不改共享runtime。须不同作者审核exact master后由Root实际执行，再完整来源评分与旧正确回归；当前不先写质量收益。派生旋转页是同源控制，不是新来源泛化。完整最终门与原件、gold、fixed05、Drafting、活动数据库／服务、已发布模型保护规则保持；本条未宣布权重发布或生产部署。

来源均在本地 .local/state/oer-quality-persistent-20261013/：R138正式报告 report-update-12/report-update-receipt.json；字段归属 assessment-independent/form-ownership-full7-source-review-01/final-paths.json；窄屏显示 assessment-independent/round-layout-ui-source-review-01/final-paths.json；阈值 full-form-classifier-threshold-prepare-01/execution-plan.json；最新实际Goal goal-current-checkpoint-16.json。四文档完整旧字节与本次收据存于 quality-current-doc-sync-20261014-02/。

**2026-10-14 R137 最新状态：整体解析质量未完成，原生 Goal 保持 active。** 正式日志为137轮／1375份SHA证据／41文档卡／441指标；Root已逐项核旧136轮、1340证据、全部441指标和历史点、五段216次计算／84次参数更新保持。本条为当前状态，下方旧日期的blocked、prepare-only或尚未评分说明按历史快照读取，不覆盖本条。

R134–R136已闭合完整来源复核：AoA同55来源域任一单观察完整引导线物理支持16→33，新增17完整项，旧16正确／116对象／4155组件／51005来源像素全保；新通道29完整／2局部／24未观察，全通道33完整／22局部／0未观察。union35/55仅作物理诊断。字段38／未填37／关系11及APL完整19状态／3组仍unknown。R135完整七页2000参数的176文字出现来源链已封，APL新通道字面13/19不替换旧normal19/19；库存与组件数不是准确率。

R137完整七页单变量max_side_len 2000→2400已Root实际CPU执行、不同作者全域独审并封口：181出现，127来源行全部纳入比较，APL同19域字面13→15但4项改善伴随2项旧正确回退；AoA亦有旧正确文字被180度方向分类误转等回退。regressionGate=false，拒绝采用，没有新增质量点或typed分；旧normal和所有旧正确输出保留。独审999 immutable pins保持，断言数与变换控制不当原件准确率。下一分类阈值消融仅prepare，不关闭分类器、不按字段调参，完整源及派生180度图作为回归对照；源变换控制不称未见新来源泛化。

完整七页、两套whole OCR variant的字段归属候选已实际CPU回放（14次投影／7页／errors=[]），保全完整normal、五物理频道、所有文字、未关联与竞争关系；不同作者完整38/37/11及19/3原件独审正在闭合，完整填写区域、glyph归属及parent/group界仍缺证，不先提分。首次PNG插件惰性加载被精确输入audit阻断的actual01 exit1保留；fresh03仅在audit前预加载PNG插件，guard不放宽，15软件控制通过后actual02 exit0。候选关系、软件通过和来源质量通过分开报告。

页首五段loss曲线说明训练样本拟合，不能读成解析错误百分比或全范围收敛；216次计算不称216个epoch。轮卡兼容result与validation的显示修复已独审及Root真实浏览器验收，136历史轮结果逐项exact、undefined 4→0；历史ledger不改。整体最终门仍包括普通CER≤0.1%、关键零错漏、完整表单/来源关系、正常最终流程、旧正确回归、独立复核及全源/泛化，不缩范围或分母。原件、gold、fixed05、Drafting、活动数据库/服务及已发布模型保护；本轮未部署或发布权重。

来源收据均位于`.local/state/oer-quality-persistent-20261013/`：正式发布`report-update-11/report-update-receipt.json`；R136源评`assessment-independent/component-x-projection-source-review-02/final-paths.json`；R135源评`assessment-independent/textual-occurrence-full7-source-review-01/final-paths.json`；R137回退`assessment-independent/full-form-resolution-full7-source-review-02/final-paths.json`；显示修复`round-result-ui-20261014-01/round-result-display-receipt.json`；最新实际Goal`goal-current-checkpoint-15.json`；owner候选`form-ownership-actual-02/terminal.json`。此前sealed收据不改，本次四文档完整旧字节另存`quality-current-doc-sync-20261014-01/`。

**2026-10-14 R133 与全程训练图最新状态：整体解析质量目标未完成。** 已发布133条迭代记录／1251 SHA证据／41文档卡／441指标；旧132轮、1169证据与全部旧评分和失败保持。AoA同55域任一单观察完整引导线物理支持15/55→16/55（历史14→15→16），唯一新正确为aoa3-leader-d-witness-address-3；旧15正确与50995来源像素missing0。新通道11完整／2局部／42未观察，全部频道16／39／0；union23/55只作物理诊断。双作者来源复核、50控制及638 input pins通过；七个旧遗漏组件89来源像素仍未被新频道覆盖，不能把新增观察数量当质量。字段38／未填37／关系11继续unknown。GCC第1.1完整定义结构66/66、SCC完整XML公式来源结构3/3保持；全文CER、正常最终流程、完整表组／来源关系、全源／泛化与语义门仍待，最终标准不放宽。

针对用户反馈“图太抽象，训练了200多轮”，已逐行回读并展示五段已完成独立训练的84 optimizer updates／216 micro forwards，epochCount=null。五段首末完整更新步平均loss分别为0.167002→0.163011（下降2.4%）、0.167002→0.148519（11.1%）、0.103032→0.028083（72.7%）、0.035112→0.006612（81.2%）、1.641892→1.627548（0.9%）。这是五段完成作业的训练计算，不是216个全数据集epoch，也不是133条解析／工程迭代都在更新权重。全部216原始点、84步均值、独立run边界、原件结果与旧局部评分均保留；loss下降不作为原件准确率。两段MinerU无可观测原件识别收益；Paddle表段有fit改善但完整结构／空态未过；FWP20有局部正常四页收益；FWP4协议仍0/4且一页新增循环，未采用。新版已经静态／DOM自检、独立原始loss／来源结论复核及Root实际桌面浏览器核验，完整loss可展开回溯。手机布局与屏幕阅读器未实测。

原生Goal checkpoint10实际回读为2026-10-13 16:33:00 UTC、status=blocked（createdAt1791891681、updatedAt1791898151）；持续目标未complete、cancel或pause，本地工作继续与原生active分开报告。主发布收据为`.local/state/oer-quality-persistent-20261013/report-update-09/report-update-receipt.json`；独立来源终封为同根`assessment-independent/index-fit-source-review-03/index-fit-independent-final-paths.json`；历史loss审计为`quality-trend-ui-20261014/history-audit-01/history-audit-receipt.json`；本次UI与文档增量另封于`training-history-ui-20261014/`，此前报告和UI收据不改。下一步先沿完整全页组件资格、mutual-next邻接、链形成与拟合的真实拒绝支路定位未入链支撑；新拒因诊断尚未执行，不能借旧spacing原因替代。新增权重训练／模型／GPU／OCR／生产采用0，原件、gold、fixed05、Drafting、已发布模型与活动服务保持。

**2026-10-13 R131 最新实际状态：整体解析质量仍不够，持续目标未完成。** 已发布131轮／1149 SHA证据／41文档卡／441指标；旧130轮、1095证据、440指标对象与分母、失败和sealed收据保持。AoA完整四页dot04实际CPU执行后，经独立原件RGB／组件／两端点复核及真实同55域scorer，任一单观察完整打印引导线物理支持由14/55提高到15/55，旧14项及33849旧源像素missing0；新频道36观察中只有一条完整支持，其余不充作完整。新频道来源域为1完整／22局部／32未观察；三频道为15完整／40局部／0未观察。累计union17→22/55只作reviewer物理诊断，第三页旧状态保留，不称新的全部端点重评或producer语义join。新增图表明确为来源物理诊断，字段／空态／关系未采用。

APL补充5个synthetic控制确认旧CTC归属门不能区分active strip内额外浅／深墨迹，含与marker连接且组件数不变的反例；只登记准入旁证，不另造成功轮，原件模型请求0。完整blank／value／typed-empty19及三组、AoA38字段／37未填写／11新关系继续unknown；SCC R129完整XML公式来源结构3/3与GCC R128完整1.1来源结构66/66保持，渲染、数学／法律语义、完整正常最终采用、全文CER及全源／泛化门仍待。原参考、分母、普通CER≤0.1%与关键零错漏等最终门不放宽。

原生Goal实际checkpoint08为2026-10-13 15:25:38 UTC、status=blocked（createdAt1791891681、updatedAt1791898151）；未complete、cancel或pause，已有unfinished目标的新建拒绝历史保持。本地质量工作继续，不能假写原生active。R131主收据为`.local/state/oer-quality-persistent-20261013/report-update-07/report-update-receipt.json`，独立源终态为`assessment-independent/aoa-dot04-source-review-01/aoa-dot04-independent-final-paths.json`（同persistent根目录）。renderer staged／final均actual exit0，ledger＝generated JSON＝HTML嵌入数据；Root已实际浏览器核AoA14/55→15/55图表及unknown边界，console warn/error为空。下一轮完整四页sealed04只读branch trace已Root actual exit0、原9/27/0/0观察exact，独立来源漏点到真实支路映射仍待；此诊断没有新来源分或参数修复。新模型／GPU／权重训练／生产采用0，原件、gold、fixed05、Drafting、已发布模型及活动服务保持。


**2026-10-13 R130 最新实际状态：整体解析质量目标未完成，继续本地迭代。** 已发布 R129–R130，训练日志为130轮／1095 SHA证据／41文档卡／440指标；旧128轮、1057证据、439指标对象、分母、阈值和全部已封收据完整保留。SCC实际2b原件完整包的保存normal／native CPU后处理已由Root实际执行exit0，再由不同作者沿预先冻结来源参考独立评分：完整parsed XML公式树3/3、分数3/3、下标18/18、来源角色42/42、m:t文字叶及原parent／child ordinal57/57、原父段落锚3/3、新节点ID与来源位置684/684、来源顺序2/2，各域incorrect／unknown均0；完整6185 native节点、34 rawParts与sourcePackage原字节、799 legacy块及旧3个flattened公式块全部保持。新数学ID明确是producer／source／part／path派生观察，仅向两个完整副本追加字段；不是旧native math token、不是主parser或线上采用。sample-14新增一个首actual3/3来源结构图表，不编造旧0/3基线。XML原字节由旧rawParts保全，树只记录parsed XML结构；完整显示／有效修订态、全文CER、数学值、法律含义、全源及泛化仍待。

AoA完整4页sealed dot02 CPU拒绝轨迹actual exit0，accepted5/12/35/0与旧new频道52观察exact；页2缺失于new频道的5个旧run／86组件均仍在实际连续链中，唯一拒绝原因是global_absolute_slope。此为已确认共享原因诊断，没有新候选来源收益；初次Python312缺numpy的exit1已保留，改复用原已安装环境，无新增依赖。旧03完整物理频道及原件保持；倾斜regular component run独立物理观察正在prepare-only，尚未实际执行或来源评分，不能把它称为水平、field或blank。APL完整blank／value／typed-empty19及三完整组、AoA38字段／37未填写／11新关系继续unknown；GCC R128完整1.1已闭，但其余深层条件／全文及全源门仍待。

原生Goal最新实际回读为2026-10-13 14:43:40 UTC、status=blocked（createdAt1791891681、updatedAt1791898151），收据`goal-current-checkpoint-06.json`；原持续目标未complete或取消，新建unfinished拒绝历史保持，本地质量工作继续，不能假写原生active。主发布收据`.local/state/oer-quality-persistent-20261013/report-update-06/report-update-receipt.json`；SCC独立终态`assessment-independent/scc-omml-actual-score-01/scc-native-math01-independent-final-paths.json`；AoA诊断`aoa-dot02-rejection-trace-01/terminal.json`，均在同一persistent证据根目录。既有renderer staged／final实际exit0，ledger＝generated JSON＝HTML嵌入数据。新OCR／模型／GPU／权重训练／生产采用均0，原件、gold、fixed05、Drafting及活动服务保持。

**2026-10-13 R128 最新实际状态：质量目标未完成，继续本地迭代。** 已追加 R126–R128：128轮／1057 SHA证据／41文档卡／439指标（原438指标对象与分母完整保留，仅新增一个GCC同66域指标）。原renderer staged／final实际exit0，ledger＝generated JSON＝HTML嵌入数据；旧125轮、997证据、训练失败、阈值、比较矩阵及sealed收据保持。GCC完整74页保存正常捕获的两次CPU结构回放与独立源评已闭：第1.1节完整66定义结构从62 correct／0 incorrect／4 unknown提高到66／0／0，定义成员行162/169→169/169、顺序关系60/65→65/65、边界62/66→66/66；两子项2/2与共用尾句1/1保持，第1.1完整来源结构组1/1。本轮只用通用配对引号＋means／shall be as defined与实际列几何，不按术语、页码或gold补造；旧01整个payload及63观察、617节点、3790行、314000 glyph库存与完整74页捕获保持。此为已暴露开发源的局部结构通过，完整GCC文字CER、全源／泛化／法律适用及业务验收仍未取得；定义引用目标解析保持unknown。

CTC空态方案在准备阶段被实际synthetic反例拒绝：35软件控制通过不能抵销额外浅色墨迹在active token strip内被误归编号的expected-red exit1；原件模型请求0，没有表单质量收益。现装MinerU官方合同无可直接复用Form／field／entry-state接口，逻辑空cell及矩阵补齐不证明源blank；未自造新VLM task。APL完整blank／value／typed-empty19及三完整组、AoA38字段／37未填写／11新关系继续unknown，原件、gold、分母和最终门不放宽。SCC实际2b原件三OMML的分子／分母、base／sub结构正在prepare-only，未执行、未评分，不提前提分。

Root于2026-10-13 14:23:37 UTC实际回读原生Goal仍blocked（createdAt1791891681、updatedAt1791898151）；`goal-current-checkpoint-05.json`保存当前工具状态。已有unfinished目标使新建被拒绝，未取消或complete旧目标来换一个小目标；工作继续与原生active分开报告。主发布收据为 `.local/state/oer-quality-persistent-20261013/report-update-05/report-update-receipt.json`；GCC独立源终态为 `assessment-independent/listentry-definition-prepare-01/gcc-definition02-independent-final-terminal.json`。本次新OCR／模型／GPU／权重训练／生产采用0，fixed05、Drafting、原件、已发布模型和活动服务保持。

**2026-10-13 R125 最新实际状态：质量目标未完成，本地迭代继续。** 当前原生 `get_goal` 回读 createdAt=1791891681、status=blocked；新建被 unfinished Goal 拒绝，未调用 complete 来换新目标。工具状态收据 `goal-current-checkpoint-04.json`／`goal-create-rejection-04.json` 与下方旧 active 快照分时读取，不能把工作继续写作原生 active。R122–R125 已追加原日志：125轮／997 SHA证据／41卡／438原metric；原renderer staged／final实际exit0，旧121轮、919证据、指标对象、分母、阈值及失败历史保持。APL完整3页真实35次CUDA BF16正常识别及自动CPU gap尾段已独立源核：身份／标题归属19/19、序列3/3、fresh gap19/19，旧35请求／raw-middle对象和更早16请求／块保全；完整blank／value／typed-empty19unknown、三完整组unknown。AoA点线02虽有14/55单观察完整支持，因丢旧1001像素／3旧leader明确拒绝替换；03独立数组保旧13对象／321组件／3959像素／10旧触及leader、missing0，新增52单列，完整leader14/55；combined union17/55仅独立诊断，字段38／未填写37／新关系11仍unknown。收据及独立评分位于 `.local/state/oer-quality-persistent-20261013/report-update-04/` 与 `assessment-independent/normal02-dot03-independent-final-paths.json`。最终质量门不放宽；表单字符支持与GCC definition frame尚在准备，不记质量收益。权重更新／生产采用0，原件、gold、fixed05、Drafting及活动服务保持。

**2026-10-13 R121实际独立来源评分已闭，持续Goal保持active：** 候选03仅新增源中立 `sourceGapObservation`，从相邻实际marker／heading／footer边界形成完整源观察区，拒绝跨标题、邻编号相叠和目标裁缺；APL完整三页的Root fresh CPU重放及独立视觉／像素核验确认新域19/19完整包含并区分相邻编号。旧midpoint域4/19、身份19/19、标题关系19/19及三组顺序3/3逐项保留；新观察区不表示打印字段边界或墨迹ownership，完整blank／value／typed-empty仍19unknown、三完整groupunknown，未计通过或错误。AoA完整四页孤立(iv)因缺前heading源边界unsupported且不造gap图，旧源域及R117三个OR保持。677先前pins、03代码12pins、169APL／271AoA输入重哈希保持；参考、分母、contains门和失败历史不改。实际封口 `assessment-independent/candidate03-independent-final-terminal.json`，新域源评 `candidate03-apl-actual-gap-source-score.json`；R121报告已追加：121轮／919SHA证据／41卡／438原metric，原renderer staged与final实际exit0，源ledger＝JSON＝HTML；Root已实际刷新回读active与sourceGap19/19，收据 `report-update-03/report-update-receipt.json`。此前R120尚未评分属于历史快照。新正常GPU自动caller仅完成CPU准备，须实际完整原件流程和独立来源回归后报告；持续Goal createdAt=1791891681不因局部轮次complete。

**2026-10-13 持续Goal实际推进到R120，保持active：** 新Goal createdAt=1791891681未取消、未complete。完整APL三页／AoA四页的保存正常结果已进行CPU源结构投影和独立源评；APL19条目身份、19标题归属与三组顺序源对应，旧正确项保持。初版编号bbox外白像素被误推为完整blank，真实补充反例4/5、exit1，R119明确拒绝；R120安全版只保可证结构和精确选区像素，完整blank／value／typed-empty19unknown，冻结观察包含4/19、15残差仍待，不计unknown为错误或通过。原参考、分母、历史失败不改，模型／GPU／新OCR／权重更新0。原生PDF三页无文字对象，不能用空文字层证明blank。实际证据在 `.local/state/oer-quality-persistent-20261013/assessment-independent/`；报告120轮／892证据／41卡／438原metric，原renderer及Root浏览器回读通过，收据 `report-update-02/`。候选03仍待实际来源评分，不提前记收益；固定05、Drafting、活动服务及已发布模型保持。

**2026-10-13 最新持续质量Goal已active：** 用户明确“不够好goal就别取消啊，再写个goal，搞起来”。Root已实际新建createdAt=1791891681、无token预算的持续Goal，从R118继续；只有已确认范围的解析质量最终门达到、必需质量项无未证明缺口且旧正确项保持时才complete，局部提分／完成轮次仅作为进展，继续active。先攻完整表单区域、空态／字段身份与来源归属，再处理复杂正文层级／条件范围等高优先级残差；沿用冻结原件参考与QUALITY-PLAN最终门，不降低标准或分母。新证据目录 `.local/state/oer-quality-persistent-20261013/`，创建收据 `goal-start.json`；下方旧有限Goal complete是R117／R118历史，不表示质量已达标。保护项和本地解析迭代授权保持，不自行部署或发布新权重。

**2026-10-13 当前Goal终态：本次两轮有限质量闭环完成，整体解析仍未验收。** R117／R118已完成完整输入、冻结同域源评、旧正确项回归、独立核验和日志追加；Root实际浏览器回读最新成绩后，工具将createdAt=1791886342的Goal标为complete（updatedAt=1791888392，用时2050秒）。此Goal目标是从R116选取下一真实缺陷并完成最小质量迭代，完成范围为AoA导出保全和APL印刷编号覆盖两项；不表示全源最终门、完整表单空态／关系或新来源泛化通过。实际工具收据 `.local/state/oer-quality-goal-20261013/goal-completion-readback-01.json`；下一来源缺口优先为完整表单区域、typed空态／槽位身份与关系，其次复杂正文层级／作用范围。不因下方历史active／blocked快照重复旧Goal或已完成的APL相同覆盖因素。

**2026-10-13 Goal质量迭代的新源证据：** 以R116为基准，已完成AoA完整四页保存产物的官方CPU导出回放，以及APL完整三页原件的真实CUDA BF16正常解析；两轮均有独立来源评分和旧正确项回归。AoA默认导出的三个源OR从2/3→3/3，只在副本导出视图投影误分类的一个OR，47旧导出块逐字节保持；同53区域导出域32/53→33/53与原raw域39/53分开，原33/38关键文字、18/21符号不改。APL只复用既有源中立区域覆盖因子，19个印刷Roman从0/19→19/19，三组5+5+9原序从0/3→3/3；16旧请求及16旧raw块保全，无新增重复或捏造名称。新增裁图仅覆盖编号，19空栏的typed身份／完整空白面积仍unknown，普通全文CER未建立完整gold，不能追认为表单全部正确。原参考、分母、失败和保护项保持，权重更新0；局部候选保留本地，整体来源质量仍未达到最终门。实际终态见 `.local/state/oer-quality-goal-20261013/assessment-independent/` 与handoff顶部，日志按R117／R118追加。

**2026-10-13 用户明确要求设Goal继续迭代解析质量：** 用户询问目前质量，不够好则再来一轮，并要求“给自己设置goal目标任务，然后迭代它”。Root已创建active Goal（createdAt=1791886342，无token预算），沿用R116与既有冻结来源参考，优先重新核实表单／复杂正文的内容和结构残差，实施最小规则／参数／必要训练改进，做完整输入同域源评、旧正确项回归和独立复核，每轮更新现有日志。未评范围不能记成错误率，局部高分不能记成全源通过；真实失败及未决归属保留。当前授权覆盖本地质量迭代，不自动切换固定05、Drafting、活动库、已发布模型或生产部署。

**2026-10-13 质量优先的本地调整恢复：** 用户确认技术栈已定、Camelot已加入PDF表格处理，要求“按照之前的方法和基准继续调整，第一优先级是保证质量”，并再次明确“继续”。允许沿用既有原件参考、同域分母、完整来源输入和旧正确项回归进行本地解析规则／参数调整及按残差必要的训练；不将微调限定为权重更新。当前Camelot实施与完整226页产物来自独立交付目录，主工作区旧R113报告不能代表今天代码状态；恢复现有报告、补登实际基准与每轮证据，不覆盖旧失败。先修复已证实的外成员续接评测可达性，再核源中立跨页关系候选；缺乏确定归属证据时保持unknown，不按目标页／预设缩写／gold补造owner或为高分放宽参考。新增质量收益须真实同域源评与旧正确项回归证明；Drafting、固定05库、原件和已发布模型保持。本条覆盖下方旧“仅调查／未启动”阶段限制，不自行授权生产切换、上传或推送新调整。

**本次局部终态（2026-10-13）：** 三方法各226页保存产物关系回放及冻结参考源评actual exit0；Stream完整已标来源组4/5→5/5、表外成员11/12→12/12、typed关系86/87→87/87，主格672/672与完整主表5/5保持。收益来自原1316→1317 Note9联合语法续接，已闭合的原1321列表不向1322延伸；不是新provider／权重训练。参考、分母及原同页组不改，开发来源评分不等于父条／法律／blind／通用或业务验收，不自行采用到固定05。详细代码、完整回放和独立评分见[handoff顶部](./HANDOFF-ocr-embedding-rerank-20261008.md)及 `.local/state/oer-quality-adjustment-20261013/`；后续扩大来源和复杂跨页形式时继续沿用完整输入、明确拒绝及旧正确项回归规则。

<!-- public-split-delivery-20261013:start -->
**2026-10-13 公开分离交付授权与最终结果：** 用户已授权实施下一轮规格并要求先安装 Ponytail、激活 hooks；本轮代码已实施、独立拆分并推送公开 fork，下方“仅编制 spec／尚未开工／未 push”属于旧快照，不覆盖本条最新状态。私仓交付之后，用户进一步要求将本地代码、冻结模型权重和数据库交付到同事的两个公开项目，并在告知数据库包含完整 GCC／GCT／SL 条文正文及历史来源路径后明确确认“模型和这份数据库一起公开”。这次授权允许公开该原字节固定05库及冻结模型，覆盖旧的仅本地／仅私仓上传限制；密钥与运行日志仍保留本地。

前后端已独立拆分：[前端 PR #6](https://github.com/s1765029698/ai_consense_web/pull/6) 与[后端 PR #5](https://github.com/s1765029698/ai_consense_service/pull/5) 均 Open、Ready for review；准确 HEAD 分别为 `d4939eca9ec68ec44e0c1302e4c4f3f287dc1d0c`、`9f1e785c4ecfcb816513fe45486fd38fb5d8e49e`。当前账号对同事 upstream 只有 READ，因此使用对应公开 fork 的 `codex/oer-vetting-advisory-20261013` 分支提交 PR，未合并或直接改 upstream main。后端公开 fork 的[模型／数据库 Release](https://github.com/Dying-Ember/ai_consense_service/releases/tag/oer-models-fixed05-20261013) 已发布，`draft=false`、`prerelease=true`；北京时间 2026-10-13 11:02:25 完成最后卷核验，11:05:28.514701+08:00 最终回读确认 9 个附件（7 卷、README、manifest）的 size 和 GitHub native SHA256 全部匹配、两 PR 均 `isDraft=false`／`MERGEABLE`、远端 HEAD＝本地＝fork、两个独立 clone clean。GitHub checks 均为空，不称 CI 通过。

公开包包含冻结模型、05 独立向量库及 provenance、模型许可说明；未额外附原始 PDF、来源 descriptor 闭包、corpus／runtime plans、活动 H2、私有上传项目、密钥或运行日志。可信 manifest SHA256 为 `5d13e569422e87a7428792dd7be5795ce1a110c699e1bd82fdee67637ce6b3c6`；Release manifest 已实际下载，并与远端源码 manifest 原字节匹配，未重新下载全部 7.23 GB 分卷。完整本地包已在全新目录实际恢复 82 文件，并核原 72 模型／数据库文件 SHA 一致、SQLite 只读 `quick_check=ok`；[本地验证收据](https://github.com/Dying-Ember/ai_consense_service/blob/9f1e785c4ecfcb816513fe45486fd38fb5d8e49e/artifacts/oer-freeze-20261012/verification.json) 与[远端核验收据](https://github.com/Dying-Ember/ai_consense_service/blob/9f1e785c4ecfcb816513fe45486fd38fb5d8e49e/artifacts/oer-freeze-20261012/remote-verification.json) 已提交推送。发布与字节恢复不证明异机 runtime、原件回取、完整业务、OCI 或 H800 验收；活动 Local05、H2、模型服务、Drafting 和主 dirty 工作区不切换，原绝对路径需显式映射，未改写冻结库。
<!-- public-split-delivery-20261013:end -->

**下一轮开发 spec 入口（仅编制，尚未开工）：** 用户指定 to-spec，要求将整体技术栈、新 demo、OER／Vetting／Advisory 写入下一次开发规格，并明确“先别开发，就写 spec”。[主规格](./specs/oer-vetting-advisory-next-development-20261012.md)及[本地任务图](./specs/oer-vetting-advisory-next-development-tickets-20261012.md)已按 ready-for-agent 编制；用户确认主验收链为真实上传→固定／项目取证→Vetting报告或Advisory答案→对应原文回取，离线解析与H800制品另验。图纸排除、Drafting冻结、05开发基准及已知缺陷保持；候选版本经验证后采用。本轮不启动代码、安装、训练、模型、迁移或部署，不创建远端issue。

**2026-10-12 新demo HTML须共同纳入整体技术栈评估：** 用户再次明确`Ref/communications`的新demo也要考虑。当前目录已核为`ConSense-CAC-Proposal-DemoV2.0.html`，SHA与已审版一致。demo的Vetting底稿／导航／裁决／报告、Advisory咨询／引用，以及现有代码的交接展示，与实际代码、源证据和既定范围共同作为[交付评估第3.5节](./delivery-stack-decision-20261012.md#35-新demo-html也是交付评估依据交互要求到真实依赖的映射)输入；不把demo固定答案、无finding默认pass、localStorage状态、已排除材料或已撤回风险上限自动采纳。整体含OER＋Vetting＋Advisory＋共用推理／检索／部署，解析子调查的限定不缩小整体范围。图纸排除、Drafting冻结保持，本条不宣称demo浏览器验收或功能实现完成。

**2026-10-12 整体交付技术栈必须包含Vetting和Advisory：** 用户再次明确两模块必须纳入评估。前述“仅解析质量”的范围限制只适用于原件残差子调查，不排除整体技术栈中的检索／证据／业务LLM／任务、会话、引用、报告与部署。整体模块及共用服务的依赖与源码缺口见[交付技术栈评估第3.4节](./delivery-stack-decision-20261012.md#34-完整交付范围vettingadvisory及共用服务的技术栈判断)。这是技术评估范围澄清，不表示所有功能已实现、已采用候选或已通过业务／H800验收；Drafting冻结与图纸文件排除保持。

**2026-10-12 本次解析技术栈评估的优先级：** 用户按内容漏失严重程度与影响范围要求优先处理表单、复杂正文，原第三项中的图纸文件随后被明确完全排除。范围内规范插图／流程示意的保全沿用原范围，后续有线复杂表、公式、扫描／隐藏OCR及Word特殊内容按原件残差处理；不将embedding、召回、排序和业务界面缺口混入解析清单。三路源证据／官方能力研究的统一结论见[技术栈评估第2.3节](./delivery-stack-decision-20261012.md#23-其他解析残差与用户最新优先级先补引擎图纸只识别身份)：先补表单结构、正文层级／读序、区域覆盖和导出保全引擎，当前没有新增第三套OCR／IDP框架的必要性证据；未宣称现有模型质量已通过，未据评估提问启动实施或切换活动库。

**2026-10-12 最新明确排除：图纸文件不参与解析。** 用户严肃明确“图纸文件不在解析之列，完全不在”，并补充“不要在图纸的细节解析上下功夫，知道它是图纸就行”。上传文件身份／路由层仅识别并标记其为图纸，然后从解析任务排除；不开展图纸正文OCR、尺寸／轴线／符号／图例精读、CAD／矢量结构或工程关系解析，不为图纸增加模型、训练或依赖。图纸以PDF、扫描图像等格式提供也仍排除，不能因格式可解析而纳入。本条覆盖旧文档中把图纸列入项目解析范围的表述；既有原件和历史记录保留。范围内合同／规范／清单中提及图纸的文字不等于图纸文件，仍按其已确认文件身份处理。

**2026-10-12 无框表之外调查的范围澄清：** 用户明确本次只问原件解析质量；embedding、召回和排序问题由后续Vetting／Advisory模块调整，不纳入本次解析改进清单。本次核查限定为完整输入／区域覆盖、正常parser文字与导出保全、读序／条款层级／源注释归属、完整图像裁切、公式／表单控件／空白／修订可见态和旧正确项回归。原件内结构归属属于解析，项目采用／法律适用判断、模型入包、业务覆盖与引用UI另行评价。补充记录见[源解析质量审计](../../.local/state/oer-beyond-borderless-review-20261012/source-quality.md)；同目录RAG／业务及封存工程调查作为后续参考，不作为本次解析残差。本澄清只限定本次调查，不更改21:00开发基准冻结后的既有安排；未启动新的解析、模型或业务作业。

**2026-10-12 Camelot评估问题澄清：** 用户询问的是“直接读取原生PDF文字层、恢复表格候选结构，再加代码解析引擎”的接入价值，不是全局provider替换。评估结论及当前代码接缝见[交付技术栈评估第2.2节](./delivery-stack-decision-20261012.md#22-用户澄清camelot文字层恢复代码解析引擎的接入价值)：该分支值得接入验证，逻辑表／Notes条件组装和native PDF表格投影仍待实现；未将用户的评估提问作为已采用、实施或活动索引切换授权。

更新：2026-10-12，Asia/Shanghai。本文是 OCR → embedding → rerank（OER）的当前范围与规则入口。准备资料、安装模型、解析、标注、切块、索引、评价或接入服务前先读取本文。规则来自用户明确指示、已采纳的 Q1–Q8、用户纠正后的 Q9、已采纳的 Q10=A、限定为轻量入口的 Q11=B、赛方范围核对记录和本轮原件核验；实现进度单独记在 [handoff](./HANDOFF-ocr-embedding-rerank-20261008.md)，通过规则讨论不等于通过实验验收。

用户后续明确更改某条规则时，在本文更新该条及依据，并同步相关文档的入口或历史说明。已确认规则继续有效；技术参数、可查证的文件事实和常规实现选择由执行者核验解决，不重复把它们交给用户决定。

**2026-10-12 今晚交付技术栈评估入口：** 用户要求结合[无框表隔离调查](./oer-borderless-table-isolated-investigation-20261012.md)、communications原型及Vetting／Advisory共同评估，尽快确定超算依赖范围以减少安全扫描变动，并说明同事尚未搭好环境。统一结论见[交付技术栈评估与锁定建议](./delivery-stack-decision-20261012.md)。这是研究与部署建议，尚未采纳／安装／扫描／部署：主体框架保持，建议独立Camelot传统候选与服务式Qdrant目标；原件质量、当前05、Drafting冻结与Q10=A边界不因该评估改变。实际镜像／Linux依赖／模型／字体制品和扫描状态不得用候选名称替代。


**2026-10-12 19:40 最新硬截止安排：北京时间21:00冻结开发基准并实际入库，随后推进Vetting与Advisory。** 用户明确“到晚上九点的时候不论效果如何，都冻结一套作为基准，并写入向量数据库”，并要求在剩余约一个半小时内最大化整体质量。此安排覆盖本文和旧Goal中“全部解析最终门通过后才做固定库/业务”的阶段顺序：21:00使用当前最佳已完成正常解析结果，允许带明确已知缺陷/unknown的开发baseline入库；不把该开发基准称为最终质量采用、blind或完整比赛验收。原最终质量标准保留为后续提高目标。范围排除、原件/版本/定位保全及Drafting冻结保持。

截止前优先有共享收益的输入/路由/整表缺口，不再做逐字符精修、盲目SFT或无收益参数轮。计划19:40–20:15执行有界完整原件解析改进并并行准备固定GCC/GCT/全部适用SL技术资料manifest与切块；20:15停止追加解析试验并把GPU交给实际CUDA embedding，20:40前准备持久向量库；20:40–21:00冻结/读回/来源回取和交接。时间为任务预算，不是已完成事实；每段实际终态在handoff和HTML记录。新provider只按完整表组比较、保native正文和旧正确项；未完成/无收益候选不替换旧完整结果、不推迟截止。使用新独立baseline Qdrant目录或collection，避免与现有Local DB锁并写；冻结记录源码/解析配方/模型制品、来源身份、覆盖/切块/实际向量计数与已知缺陷。开发baseline供Vetting/Advisory开始测试和修改，不复用未填2a模板。


## 授权与比赛任务

**2026-10-12 当前页面热修例外：** 用户报告外部浏览器审阅修改缺少标记，连续授权“继续修”，并要求增加内存、明确本机128GB。此次只恢复旧前端页面与受2GB堆耗尽影响的后端运行；后端堆配置已可持久设置为16GB。随后用户指出点击修改块后仍展示无关变量证据，并明确“直接热修吧”：允许修审阅块→实际已保存动作→相关变量取值／证据来源的点击联动，单变量直接展示，共同动作立即展示相关变量及各自证据，人工修改／指引清理／无法归因分别说明，不把上次选中的变量当本次来源。此为窄范围交互修复，识别harness、确认值、已保存正文及排版仍冻结，OER原件质量主线继续；实际部署与浏览器验收以handoff增量为准。

**2026-10-11 最新阶段安排：先覆盖各类文件的正常解析基线，再逐轮提高最终准确度。** 用户明确“先保证每种文件都有个差不多的水平，然后再微调”，并解释微调是慢慢提高最终准确度，随后指出逐字符细抠会影响时间。当前解析阶段先做覆盖轮：按范围内文件／任务家族复用已有真实完整输出，补齐缺少正常基线的家族，优先修漏页、漏条款、输入缺失、错误读序／整表归属、条件范围错挂等明显业务缺陷，形成逐类能力矩阵与主要残差。随后提高轮按共享影响范围和业务风险处理问题，解析规则、参数和必要权重训练都是手段，不把微调理解成必须SFT。已有作业安全收尾；没有新归因不为同一小区域追加精修轮次。

现有“CER≤0.1%、关键项零已知错漏”等是最终解析采用的验收线，不是每类探索基线才能展示或继续调查下一类的前置。基线覆盖完成不冒称最终门通过；所有所需固定资料仍须最终解析验收后才进入固定库质量。字符差异由脚本批量计算，原件参考与输出分离；人工优先核关键文字、作用范围、复杂表格和自动差异区域，避免把所有页逐字符手工雕琢当当前默认工作。范围排除、质量第一、固定库优先、Drafting冻结及后续工程后置保持。

**2026-10-11 当前 Goal 与验收顺序：各类正常完整解析基线 → 渐进提高解析质量 → 固定资料向量库质量 → 项目接入与业务 → H800。** 10-11 创建时 Root 已验证新 Goal 为 active（createdAt=1791724559，无 token 预算）；10-12 曾读回 blocked，用户明确“继续”后实际原件质量工作恢复，本次最新工具已读回 active（updatedAt=1791768556），目标身份不变，未自行重建。此前报告保留当时工具状态，不冒称目标完成。createdAt=1791721859 是此前目标的历史创建记录，不作为当前目标身份。当前18个任务家族均已有完整正常输入基线，继续按共享缺陷和业务风险提高；当且仅当固定 GCC／GCT／SL 技术资料的全部所需来源范围解析验收通过，才进入固定库切块、embedding／rerank 与检索质量。固定库通过后再做项目资料接入、来源兼容、官方题／Vetting／前端及发布，最后进行 H800 部署与推理验收。当前阶段只推进原件解析、监督与必要训练，每轮训练／有新质量证据后更新现有 HTML。

**2026-10-11 最终部署目标已确认：Kubernetes（K8s）＋单张 H800 80GB。** 后续从独立、已验证的 Linux 环境建立目标镜像及依赖锁，不复制 Windows venv；已有本地 Linux MinerU full 成功路线与具体证据见 [handoff 当前部署记录](./HANDOFF-ocr-embedding-rerank-20261008.md)。冻结前核验 NVIDIA GPU device plugin、容器 runtime 与 GPU resource 配置，持久保存 models／raw／parsed／index，并用单卡阶段资源调度避免 OCR 与业务 LLM 共驻冲突。集群版本、runtime、storage／PVC 能力及最终所选 LLM 的同卡管理方式尚未确认，必须按实际集群验证；不把 H800 总容量当作 OER 可用余量。约120B为历史候选，不是规模要求，选型遵循下方2026-10-12最新任务质量／上下文规则。当前仅确认部署目标，尚未制作 K8s manifest、构建目标镜像或部署集群；部署准备后置，不阻挡当前原件基线与渐进提高解析质量。

K8s GPU 与存储边界：默认 NVIDIA device plugin 的 `nvidia.com/gpu` 通常按整卡资源分配，不等于为每个 Pod 隔离显存额度；time-slicing 等共享配置也不能自动证明显存隔离或与赛方 MoE 安全共驻。GPU 调度仍须结合实际模型所有者、显存峰值与阶段释放／恢复验收。当前 Qdrant Local 为文件式、单进程所有者，不能让多个 Pod 直接共写同一个 local 路径；后续需要多副本或独立部署时，验证服务式 Qdrant 的持久卷／集群配方，或保持明确单写者方案，不在当前解析阶段迁移。这些集群能力在后续工程阶段实际核验，不把预先指定集群版本或访问方式作为用户必须补答的前置。

**2026-10-12 部署研究澄清：OCR 与业务 LLM 不会同时使用，允许按阶段分别加载／卸载。** 用户要求全面分析各策略，并明确业务逻辑已经清楚，不重开业务访谈。随后要求按 LLM 实际参与的任务类型建立选型与评估基线，**不限定约 120B MoE**，其他 dense／MoE 模型均可比较；用户报告满血 MiniMax M3 官方 API 已取得不错的 Drafting 效果，作为质量参照保留。约 120B 继续是历史资源候选／赛方模型待核信息，不是最终主模型必须达到的规模。正式比赛模型供应／替换规则仍按实际赛方资料核验，官方 API 的开发质量参照不自动成为额外比赛算力授权。具体研究见 [部署策略](./oer-llm-deployment-strategy-research-20261012.md) 与 [任务评估基线](./llm-task-evaluation-baseline-20261012.md)；它们的技术建议和未实测成绩不作为已部署状态。当前解析质量主线、Drafting harness 冻结及工程／H800 后置保持；研究不会启动新的 Drafting 实现或服务切换。

**同日最新选型修正：先依据实际任务分类的公开评测表与可复核测试经验选择，显存放在质量筛选后的部署准入。** 用户明确新的小模型可能优于旧的大模型，不能由参数量、dense／MoE或静态权重排主次，也不能仅列未来测试方案代替当前证据调查。主方案按**至少256K上下文、优选512K**决策；精确token上限、原生／官方扩窗、实际长文质量和部署验证分别记录，窗口包含实际输入、历史、推理及最终输出，短窗模型只能保留作能力对照。用户指出本机Bonsai27B已试且效果不足，实际制品为Qwen3.8-27B底座的Ternary-Bonsai-2-27B-PTQ1_0；须把本机失败与M3正面运行纳入选型，不能把未测旧版27B重新列为默认首选，也不把三进制制品成绩泛化为同底座BF16／FP8实测结论。研究更新见 [质量与长上下文选型](./llm-task-quality-selection-256k-512k-20261012.md)，没有因此授权修改冻结harness、加载新模型或切换服务。

**同日最新归因补充：用户指出本机显存不足、上下文配置可能影响Bonsai效果，并要求调查更大模型进入单H800的办法。** 已保存第五轮实际配置为64K，尚无完整256K／512K业务验证；本机配方FAIL不能升级为底座或H800足窗口下的模型能力否定。历史18项清单确实被输入分片，但第五轮Bills／Sections完整短源已入包，保存引擎记录没有窗口耗尽证据，具体资源因果仍待受控验证。权重量化、GPU读取CPU权重、CPU专家计算、专用lookup offload及活跃KV优化分别研究；prefix缓存offload不当作单条活跃512K容量证明。具体证据与候选见 [更大模型与上下文归因](./llm-h800-larger-model-and-context-strategy-20261012.md)。Qwen3.8-27B官方FP8仍是本地第一顺位验证建议，Flash-Next混合驻留为更大质量挑战者，均未采纳或完成H800验收；本轮不启动新推理、改冻结harness或切换服务。

**同日最新联合选型口径：Drafting、Vetting与Advisory必须一起评估，Vetting和Advisory均先通过RAG初筛。** 不从Drafting的抽取成绩或M3正面体验推定另外两模块通过；重点比较相关完整证据包之后的条件／例外／修订理解、跨来源审查、完整发现、有据回答、引用和缺证处理。RAG召回／结构扩展／排包缺口与LLM拿到证据后的错误分别评价；初筛命中不等于必要依据完整，零发现不等于全面无问题。闭卷知识、coding及纯检索分数不主导三个模块的LLM排名。至少256K、优选512K总窗口保持，不因RAG改成短窗或裁掉完整条款／表组。研究判断见 [三模块RAG联合选型](./llm-three-module-rag-selection-20261012.md)，当前第一顺位与挑战者仍是未采用建议；不启动新业务推理或修改冻结harness，原件质量主线及后续工程顺序保持。

**同日完整架构分析报告：** 用户要求将上述研究整理为可交给架构agent的详尽报告，统一入口为 [ConSense LLM选型与OER部署完整分析报告](./consense-llm-oer-architecture-analysis-report-20261012.md)。报告整合三模块任务／RAG责任、公开分数与本机结果、256K／512K、单卡全部主要显存路线、K8s所有权、材料投影、评估分母与后续实施交付物；第一顺位与挑战者保持研究建议，报告交付不改变当前解析主线、冻结项或运行授权。

**2026-10-12 用户同步可能的 LLM 定稿依据：** 用户指定 [ConSense LLM选型与OER部署完整分析报告](./consense-llm-oer-architecture-analysis-report-20261012.md) “可能会作为我们最后的LLM定稿”。后续设计沿用该报告作为最新候选依据：Qwen3.8-27B官方FP8为共用第一顺位验证建议，Flash-Next为复杂Vetting/Advisory挑战者，M3官方API为分模块质量参照；至少256K、优选512K总窗口、完整RAG证据、单H800/K8s及OCR/LLM分阶段使用保持。用户的本次同步不是正式模型采用或运行切换；三模块质量、精确制品/引擎与目标环境仍按报告待验证项记录。当前OER原件质量顺序及Drafting冻结不变，不因此提前下载/启动候选、改在线配置或做调度工程。首版图形目标仍是准确返回完整原图/表组与必要文字限定，不扩为解释箭头或隐含工程关系。

**“解析质量过关”的统一标准**见 [质量计划顶部](../tools/oer_training/QUALITY-PLAN-20261010.md)：完整适用页／条款覆盖100%，关键文字／层级／条件／例外与完整表组零已知错漏，来源定位正确，正常完整parser产物及旧正确关键项回归通过，独立源核的普通正文CER≤0.1%。此数字是本项目新设工程验收线，不是模型官方保证或已取得成绩；抽检分母、全核关键项、未逐字核对范围分别报告，不能以抽检成绩追認全库字面正确。固定版本成果验收与新来源／换版泛化分别判断，必要未知不自动放行。当前完整解析门未过，旧文档的兼容／接入优先安排仅为历史，不再执行。

**2026-10-11 最新执行顺序：先确认原件解析质量，来源兼容与业务接入后置。** 用户再次明确纠正第一优先级：先核范围内原件的完整文字／条款、表格／空白／勾选、旁注、读序及跨页归属；针对正常完整parser内的真实缺陷修解析代码、补完整监督并做必要训练。哈希OOM、来源资格／绑定、Java或测试启动兼容、发布／登记／索引接入不再作为当前主线，也不作为离线原件解析质量与训练的前置。停止这些方向的新实现、测试、编译和部署；已经启动的自有作业仅安全收尾并保留真实终态。已有候选、失败和服务保持，不回滚或删除，不暂停整个OER目标。解析质量确认后再恢复这些后续工程，仍需它们通过后才能完成全链业务验收。不能用兼容测试、来源失配拒绝或index ready替代解析成绩，也不以工程修补吞掉模型／原件质量调优时间。

**2026-10-11 用户最新明确优先级：质量第一，速度慢可以接受。** 先保原文、完整条款／表组、条件和例外、表格单元格归属、勾选／空白、跨页续接及引用正确，再做性能优化。当前提速基准和吞吐调优后置；不以提速减少来源核验、截断内容、降低解析分辨率或采用尚未通过整链质量验收的权重。先定位完整解析链路的实际失败，单因素对照并保全旧正确项，补齐正常来源接入后用赛方样题和 Vetting 报告验收。训练页拟合、程序成功退出和索引 ready 均不能代替业务质量通过。

**2026-10-11 最新任务口径：当前只有 OER 一个持续实施任务。** 解析质量、参数／必要训练、来源核验、索引与业务接入是该任务内部的并行工作，不是同时继续 Drafting。已交付 Drafting 内容实现及现有运行保持，识别 harness 与确认值继续冻结，新的 Drafting 功能／排版实现、测试和部署不在本轮执行；OER 修改时仍核验这些保护项。下文 Drafting 热修与交付记录按当时授权的历史阶段读取，不能据此重新开启第二条任务。

2026-10-09 用户明确要求了解这些文件并实现、部署 OER。此前 2026-10-08 的“只改文档、不改代码”是历史阶段限制，已被本次 OER 实施授权取代。当前实施包含 OER 必要的模型、运行环境、来源结构、索引、接口及其验证。其他模块的业务规则不因这次授权自动扩展；此前撤回的风险数量上限试验仍保持撤回。

2026-10-10 用户同时授权 Drafting 直接热修，并明确“变量识别的 harness 不要再动了，保持现状”。当前 Drafting 工作限定在已有确认值到生成正文、源码定位／绑定、审阅差异和 DOCX／PDF 版式的一致落实；不修改识别提示词、候选门控、recall、识别预算或用户确认值。现有识别文件的工作区增量包含此前历史修复，不能为了此次限制回滚那些文件；本轮按冻结 SHA 保持。OER 仍并行实施，解析或检索调整不据此重新发起用户变量识别。

同日后续用户要求继续OER，并补充PDF中变量影响范围的星号清理不彻底、页眉页脚位置不统一，要求对照2b样板文件格式修正。这项授权继续属于Drafting生成／审阅／排版层：先比对2b项目NTT／SCT／SCC与本次三保存稿，区分模板编辑星号、实际正文字符、原生header/footer和正文中的手工页眉页码，再形成可复核的清理与版式规则。不能全局删除所有星号、改用户确认值或重调识别harness；原件不改，生成稿变化进入操作／布局记录。2b格式可以作为样板证据，不据此复制其中另一项目的取值、正文采用决定或答案。星号、页眉页脚、空页／孤标题及目录页码缓存分别验收，不以其中一项通过宣称完整PDF已通过。

同日用户询问上述页眉页脚、删后过空、重编号及重新排版是否需要等OER确定部署，若需要则暂停排版。当前三份原生DOCX的已核源段落／分节及业务操作可精确定位，故已查明原因的生成／渲染修复继续，不以OER为前置：原生footer、已清空正文范围的分页属性、Word原生编号与PAGE／TOC字段各按自身证据核验，不做PDF坐标后加工或从OCR读序重造Word文稿。未知业务分支、法律上仍需保留的Not used／章结构不由排版裁定；陌生PDF／扫描原件或无法可靠定位来源归属的布局问题，才保留待OER验证。此为当前工程依赖判断，不追认尚未完成的footer、编号或目录验收。

**最新顺序覆盖上一段的继续执行安排：用户随后明确指出模板换版适应是关键，要求“先确认变量和修改内容对，版式问题等OER”。立即暂停新的页眉页脚迁移、分页／空白压缩、重编号、目录更新、重新排版及纯格式星号清理的实现／测试／部署；已启动的自有渲染只安全收尾并保留证据，不发起下一轮。已部署历史修复保持；未部署候选保留在忽略的owned目录，不应用主源码或用户文稿。变量识别harness仍冻结，继续核对确认值→修改计划→实际保存正文一致性，未知业务决定不按排版需求补造。OER继续推进，并须先确认新模板的来源身份、原生story／条款层级、修改范围定位及版本失配守卫，再恢复版式工作。OER解析本身不等于Word编号／字段／排版执行器已实现；换版来源结构与生成执行接缝分别验收。**

用户随后进一步明确交付次序：先完成NTT／SCT／SCC对应变量值的修改功能，整理给业务确认，同时全力推进OER。内容阶段的完成门为确认值、实际修改计划、源／保存DOCX、操作／范围记录与前端审阅一致；有值却漏写／错删是执行缺陷，缺少采用形式／映射则逐项列入业务确认，不把未决值猜成确定。供业务确认的文稿按真实保存revision导出，版式未验收状态明确保留；不擅自向业务人员发消息或发送文件。

### Drafting 指导说明的条款作用范围（2026-10-10 三处截图核准）

指导说明按其明确条款引用、原生条款树和表格／单元格关系确定作用范围，不能按最近一个段落归属，也不能把删除指导说明等同于业务正文已改写。完整条款的适用条件与其中括号短语的局部条件分别记录、执行和展示。原生 DOCX 优先保留 story／表格／行／单元格及条款层级；跨页或 PDF 来源由 OER 保全物理页、框及续接关系。该结构分析继续实施，最终分页／页眉页脚／重编号／纯格式清理仍暂停。

| 指导说明 | 完整内容范围及条件 | 已核处理方式 |
| --- | --- | --- |
| SCT6(1)(c) 右侧 “For use where site formation works are involved and where … PRE.B9.260(4) is used” | 完整 (c) 引导和 (i)／(ii)／(iii)，跨两个原生表格行；两个适用条件是 AND | 已确认 `siteFormationWorks=false` 足以判不适用，采用同条款2b样板的 `(c) Not used.` 形态并清三个子项及所属注，保留前 (b) 和后 SCT6(2)。true 但 PRE 采用未知、或工程事实未知时保留 pending。此前因缺 PRE 将明确 false 也留 pending 的分类过严，已由本次原件核验纠正。 |
| “Condition SCT6(2) below applies where … domestic block(s)” | 完整 SCT6(2) 及其 (a)／(b)，止于下一个父级 SCT6(3)；不包含 SCT6(3)(c) | domestic=false 时 `(2) Not used` 并清整个 (a)／(b)；true 时保留整组。当前 true 的正文保留正确，删除注不得据此把父动作报成业务 applied。 |
| “Condition SCT6(3)(c) below applies where … domestic block(s)” 和右侧 “Delete the words if precast façade is not applicable” | 左注管完整 SCT6(3)(c)；右注仅管其中 “and the submission for special terms of payment” 括号短语 | domestic=false 时整项 `(c) Not used`；domestic=true、facade=false 时保留主句，仅删除指定付款短语；两者 true 时保留正文与付款字词。未知值不当作 No。两个条件及注清理不能合并为同一个业务作用范围。 |

当前标准 SCT 源 SHA 为 `7def01d62e07b35dd86beeff995e0e37d73ce18adca2746e2a6f6d9bafb5aaa4`；本次2b处理形态证据 SHA 为 `6d7802ea7b094124c0ddebb0b448c7e6bfe72828ffbc91ad1c30133902a6f64c`。2b只支持同条款的处理形态，不提供当前项目的事实或采用值。表中规则不是固定段落序号的换版通行证：来源版本／条款树／边界不匹配时拒绝自动写入，重新确认完整范围。独立原件核验记录见 [三稿审阅现场排查](./testing/drafting-review-live-audit-20261010.md) 的最新作用范围增量；实现、部署和实际三稿验收分别更新。

本轮scope内容执行已热部署并验证实际capture04；正文执行、编辑清理、导航条号标签分别验收，不能因其一通过追认另两项。原生同一outer table含多个条款时，whole_table证据不作为whole_clause修改范围；局部付款短语必须独立native channel／UTF16范围／文字身份，保留父条件。通用换版实现候选继续，自动discovery尚未实现，不以人工source-only sidecar冒充自动条款识别。业务确认包保留14待核事项及暂停版式状态，用户自行发送。

同日后续指示规定当前顺序：先完成 SL、2b 页面布局及文件身份调查，再与用户沟通整体 OER 方案。已有实验、实现草稿和失败记录保留；整体方案沟通并确定前不继续激活新的整体架构或切换在线业务后端。调查结论、方案决定和部署验收分别记录。

上述调查已完成并汇总在 [原件布局与上传路由调查](./oer-source-layout-and-routing-investigation-20261009.md)：2b 全 35 文件逐件调查、12 PDF 的 258 页布局普查／缩略图目视和 24 个高清样本、23 DOCX 原生普查及 39 个代表派生页目视，另有 SL 原页／条款边界和现有上传源码核查。该完成状态指调查阶段；全部原页文字／cell、真实检索和在线业务验收仍未完成。Q1–Q11 的业务取舍已经收敛，用户回复“好的”认可 [整体收敛稿](./vetting-ocr-embedding-rerank-grill-20261008.md)，接下来按方案分阶段实施与验收，不重启共同理解确认。

### GPU 优先与辅助层设备分工（2026-10-10 用户最新修正）

2026-10-10 用户在核对官方三项依据后进一步明确：**最终部署在 H800，MinerU 按 `mineru[full]` NVIDIA 安装与吞吐路径处理。** 当前固定版本仍为 MinerU 4.0.10；后续目标环境依赖配方和完整 worker 的调优以这个 extra 为准，不以默认小模型 ONNX CPU 安装作为 H800 最终配方。已完成的 CPU 辅助运行保留实际身份及成绩。`[full]` 安装成功不等于全部辅助模块已使用 GPU；逐模块核验准确版本的 provider、实际设备、精度、完整输入、峰值和整链吞吐。官方明确支持或推荐 CPU 的具体辅助路径仍可按证据保留，主 VLM／embedding／rerank 的 CUDA 规则保持。本机 Windows 不支持的目标依赖须在本地隔离的 Linux 目标环境核验，不能为安装 extra 干预其他服务、静默退回或追认 H800 已运行。

用户先要求“入口统一改 cuda，别显式选了”“能用 GPU 的一律 GPU”，随后进一步明确：**如果 MinerU 辅助层确实官方推荐 CPU 就可以，须灵活处理，不能机械执行全 CUDA。** 最新修正优先。统一入口继续默认把 OCR 视觉语言主模型、embedding 和 rerank 的主要数值计算放在 CUDA，调用者不必手选设备；完整 parser 辅助层按准确版本的官方建议／设计及实际全链精度、耗时、显存选择已声明的分工，不为设备标签一致而强行改图或移植全部小模型。原生 POI／PDF 文本层、文件读写、JSON／SHA、BM25、数据库及当前 Qdrant Local 查询继续使用 CPU。

对 MinerU layout／OCR／table／formula 等逐模块核对官方文档和源码，区分明确性能推荐、基础兼容路径、代码默认与异常 fallback。单纯默认 CPU 不能冒称官方性能推荐，列出 CUDA provider 也不能冒称真实 GPU 运行。官方建议使用 CPU 的辅助路径可按正常分工保留，结合端到端实测判断是否值得迁移；依赖未支持、设备初始化失败后意外切换则保留失败和真实状态，不用正常 CPU 分工掩盖异常。当前研究结论及选择在 handoff 更新，历史严格全 CUDA 探针保留原实验身份，不作为新规则的必过门槛。

启动及模型调用核验所选设备；health、运行配方、模型日志和缓存身份记录每个模块实际 device／dtype，CPU 辅助与 CUDA 主模型分别表达。主模型 CUDA 不可用或显存不足时不静默换成 CPU，也不让入口接受未知 auto 配方。CPU 文档 embedding 或兼容收据不得冒充 CUDA 配方；辅助层分工不改变这个索引身份要求。设备、依赖、精度、token 预算或模型版本变化绑定相应新运行身份，不据设备选择追认 FP16／BF16 对照通过。

本机 A4000 16GB 和赛方单 H800 80GB 按主模型阶段调度处理。容量不足时保持完整输入并排队、减小已验证 batch 或按阶段卸载／恢复自有 GPU 模型；无法准入时明确报告资源问题，不截断关键上下文／表组。其他 GPU／WSL 服务继续保全，Bonsai 继续抑制。历史 CPU 基线和严格 CUDA 候选分别保留，不因新规则重贴设备或质量结论。

### 本地调试与超算发布边界

2026-10-10 用户进一步明确当前实施顺序：**现在还不到冻结打包阶段，先配置本地算力资源和统一入口、修正架构，再贯通并调优 OER 流程代码及模型，最后验收并冻结发布。** 当前优先主模型 CUDA／辅助设备按证据选择的完整 parser 和原生 producer 作业入口、离线准备与在线查询职责、来源保全及索引／预算残差；按原件标注和归因开展参数对照及必要训练。模型仓库资产的准备、测试源码副本和运行证据保留继续进行，但不将它们当作最终发布包，也不以打包工作替代尚未完成的全链与质量调优。完整链随包交付、固定版本复用及换版应对要求保持，发布制作与 H800 验收放在本地代码／模型／业务质量验收之后。

2026-10-09 用户明确纠正：**在本地调试模型参数，再打包部署到超算；超算平台修改代码会触发大量扫描，不作为开发迭代环境。** 默认在本机 RTX A4000 16GB 完成解析配置／参数消融、数据标注、必要的轻量训练兼容试验、完整 parser 回接及业务回归，再冻结发布包。H800 80GB 用于部署和推理验收，核验运行兼容、真实显存／吞吐、整批调度与模型恢复；不默认在那里训练或现场改代码。

发布包绑定代码、目标环境依赖、权重／合并模型、tokenizer／processor、任务模板、配置、规范化／路由规则、索引／缓存身份、回归样本清单、启动／验收脚本及回滚版本／SHA manifest。Linux／CUDA／H800 的目标适配在本地可复现的隔离环境中尽量预验证；本机 Windows／A4000 通过不追认 H800 运行通过。模型或配置变更也不假定免扫描；目标环境发现问题时回本地修复并形成新发布版本，不能依赖平台现场补码。此边界是当前执行要求，不表示发布包已制作、已提交扫描或已部署。

本机16GB是本地训练评估预算，80GB的训练算术仅为技术参考，不作为本次默认训练地点。先本地校准与工程修复，再按残差决定是否做小batch／冻结模块／gradient checkpointing的轻量微调。若本机无法保留完整关键输入／target或完成导出回接，不以静默截断／降质强行过检，也不自动转到超算训练；训练地点与规模需另行评估。

比赛的三个功能及文件范围依据 [Brief 核对记录](./archive/team-update-20261004/communications-alignment.md) 与 [业务范围表](./archive/team-update-20261004/business-question-scope.md)：

| 功能 | 已确定边界 |
| --- | --- |
| 起草 | 输出 NTT 正文、SCT 正文、SCC 正文；按标准编辑指引处理并移除最终文稿中的编辑指引。附录和其他文件可提供参数／关联依据，不扩为起草交付。 |
| 审查 | 范围内的合约文件、附录、项目 PRE、适用标准及项目要求；跨文件冲突、引用、采用版本、条件及文字问题均可核查。审查可独立执行，不要求先由系统起草。 |
| 咨询 | 按选定合约及适用依据回答，包括签约后问题，提供原文出处；背景不足时询问，条款不能支持时明确未知。 |

### Q9：起草模板与审查／咨询资料隔离

用户在本次总体方案访谈明确纠正：NTT／SCT／SCC **标准模板仅供 Drafting**，不参与 Vetting／Advisory 的待审对象、检索候选、审查／咨询依据或提示上下文；不能因六来源可预部署就把三份模板加入它们的索引。Vetting 与 Advisory 共用范围内的项目合约原件、适用标准及其解析／索引证据。解析工具和存储实现可以复用，业务资料权限不因此共用。

项目实际提供的 NTT／SCT／SCC、或明确作为待审项目稿提供的起草成果，与未填标准模板分别识别；范围内的项目文件继续作为实际对象处理，不按 NTT／SCT／SCC 文件名一律排除。GCC、适用 GS／SL 技术参考与项目已纳入的 GCT 等保持原有角色／采用规则。Drafting 需要的项目事实不因模板隔离而被删除。

Q9 接受的是上述边界和 Vetting／Advisory 共用，不表示用户采纳了此前“三模块共用”的任何选项，也不表示当前源码已实现模板隔离。历史固定六来源和运行收据保留原事实，活动方案按本节的模块权限处理。依据见 [ADR 0003](./adr/0003-separate-drafting-templates-from-vetting-advisory.md)。

### Q11：审查发现作为 Advisory 的轻量入口

用户采纳 Q11=B，并限定“只作为 advisory 模块的一个入口，不要搞得太麻烦了”。首版将选中审查发现的问题描述和原文引用带入现有 Advisory 问答，作为可编辑的问题草稿与检索线索；用户可以继续提问，普通独立咨询仍可直接使用。该入口不另建咨询模块，不增加审批、整改状态或复杂的跨模块工作流，也不自动修改审查报告或合同。

Advisory 仍核对当前选定项目原件并独立检索回答，审查意见不成为权威证据、不进入原件条款索引。关联来源已变化时使用现有版本核对提示，并根据当前原件回答，不能把旧位置当作当前证据。问题、引用及必要的来源身份即可表达入口上下文；不复制整份报告或另建专用索引。这是已确认的产品边界，入口尚未实现，不据此激活新架构。

上述 Brief 的原始 PDF 当前不在本工作区。本轮重新读取了已同步的原件核读记录、赛方 `00_List` 原件及相关 Q&A，并以用户最新明确指示固定下面的范围；不能把既有记录写成本轮重新读取了 Brief PDF。

### 2026-10-14 Advisory 能力对齐入口

用户已明确本轮模块及产品经理确认的合同咨询提示词均属于 Advisory。已采纳：不足依据状态保留经验证的有限分析和补问；自检内部记录、正文说明限制；参考 Codex 实时报真实阶段，正文核验后分段流式发布。另明确要求点击引用加载完整源文件并准确定位，以及自然问法的 T6 流程图 harness 重点验收。范围与隔离规则保持；当前产品分支已收敛，实施候选及待确认状态见 [Advisory 能力对齐](./specs/advisory-capability-alignment-20261014.md)，有限分析边界见 [ADR 0004](./adr/0004-preserve-validated-partial-advisory-under-insufficient-state.md)。旧 Vetting 访谈稿为历史核查，不是本轮实施输入；本段不表示业务代码、运行提示词、数据库、模型或浏览器验收已完成。

## 直接排除与仍须处理的内容

用户 2026-10-09 明确表示比赛不会提供以下文件，要求直接排除；又明确排除 SL 的非技术章节。这是已确定范围，不能再写成“最终比赛可能需要补齐”。

| 内容 | 当前处理 |
| --- | --- |
| BQ、SOR、General Summary 等计价文件 | 范围外；不下载／部署、不作为业务条款索引、不要求补齐、不作为解析或验收缺口，不开展工程量、报价或价格表核算。 |
| PRE 以外的 works-related PSS，即项目工程技术 PSS | 范围外；不作为审查／咨询文件，不部署或要求补齐。目录中的技术分项数量不构成待交付数量。 |
| SL 标准库的非技术章节 | 范围外；从活动参考索引排除，完整原件仍保留作身份及溯源容器。 |
| 项目 PRE | 范围内；与 SL 的 Preliminaries 参考库区别处理。不能因排除工程技术 PSS 或 SL PRE 而排除项目 PRE。 |
| 适用的 GS／SL 技术章节 | 保留为参考依据，按项目实际采用的版本和适用关系使用。不能因排除项目工程技术 PSS 而连同技术标准库一起排除。 |
| NTT／SCT／SCC 中 Bill 编号、名称、发放／递交方式及关联引用 | 保留这些正文所需输入及同步关系。出现 BQ 或 General Summary 字样不使整个正文范围外。 |
| GCC／SCC 付款、错误修正及价格调整机制 | 保留条款解释与应用；这一职责不扩大为计价文件审查。 |

赛方 `00_List` 明写 “A set of tender documents excluding Bills of Quantities and General Summary”。目录中技术 PSS 的 `Not provided` 属于材料组成事实，不能报告成比赛必需资料缺失。此前将它们称为“缺失项／部署缺口”的表述已纠正；13／14 的目录计数差异不增加任何任务或阻拦。

APZ 等已提供文件中的未提供页只记录具体覆盖事实；有明确的范围内条款依赖时，才局部说明该判断无法核验。范围外内容的缺席不会使整份结果标为不完整。

## SL 的原件与章节选择

当前原件：`26_Specification Library_SL2022_042024_Batch02.pdf`，4,300 物理页，SHA-256：

`6331c283da806846a06644814fa2271182314dbc2235c711a16e8492faaa0492`

以下边界来自原始目录／书签并已对照 25 个原始页面视觉核验。页码均为从 1 开始的原 PDF 物理页，区间包含两端；印刷页号不作为范围路由依据。

| 原件章节 | 物理页 | 活动索引用途 |
| --- | --- | --- |
| 封面、README、总目录 | 1–21 | 保留组成／版本元数据，不作条款检索 |
| SL Preliminaries Specification | 22–1126 | 整库排除 |
| Architectural Works | 1127–1855 | 技术参考，保留 |
| Drainage and External Works | 1856–2151 | 技术参考，保留 |
| Structural Works | 2152–2602 | 技术参考，保留 |
| Demolition Works | 2603–2658 | 技术参考，保留 |
| Foundation Works | 2659–2757 | 技术参考，保留 |
| Soft Landscape Works | 2758–2830 | 技术参考，保留 |
| Building Services | 2831–3911 | 技术参考，保留 |
| Civil Engineering Works | 3912–4138 | 技术参考，保留 |
| Geotechnical Works | 4139–4300 | 技术参考，保留 |

活动技术库共 3,174 页；21 + 1,105 + 3,174 = 4,300，无顶层区间缺口或重叠。技术库内部的 General、定义、技术附录、条件和例外仍保留，不能按这些单词删段。技术库中引用 SL PRE 的文字仍保存原文，但不据此将已排除的 SL PRE 重新纳入检索。

对应机器边界见本机 [SL scope manifest](../../.local/state/sl-scope-bookmarks-20261009/sl-technical-scope-manifest.json)，原页视觉核验见 [scope receipt](../../.local/state/sl-scope-bookmarks-20261009/sl-technical-scope-receipt.json)。这些证据位于 ConSense 根目录下忽略的 `.local/state/sl-scope-bookmarks-20261009/`；异机需自行准备资料和可复算清单，仓库可携带规则见 [来源部署清单](../../docs/oer-source-deployment-manifest-20261009.md)。库边界核验不代表 3,174 页 OCR 或逐字语义验收。

历史 12 个 SL 风险页中，492、494、496、747、986、987、1006、1008、1105 位于排除库，不属于当前验收分母；1329、3437、3438 仍在技术范围内。历史结果保留，不重写为新范围内通过或失败。

范围配置绑定原件 SHA、版本和完整章节清单。更换 SL 版次或字节后重新识别目录并建立新清单，不能将上述页码直接套到新文件。跨越纳入／排除边界的 chunk 应在上游依据原始块拆分，保留位置；不能截取模型输出字符串后冒称完整结构。

2026-10-09 用户进一步指定：SL 技术库按 clause no 构建主层级和条款切块，完整保留所属表格／图像定位；高度相似且量大的资料需要模型调整与质量验证。具体规则、编号变体和模型调整顺序见 [SL 条款层级与模型调整](./sl-clause-hierarchy-and-model-adaptation.md)。编号是定位与结构依据；无独立编号的标题、子项、续表、图例、注释继续归属于实际父节点，无法确认归属时保留 unknown，不为整齐而发明编号。

## 预部署、比赛替换与答案隔离

| 资料 | 生命周期规则 |
| --- | --- |
| 2a 的 NTT／SCT／SCC 标准模板 | 按准确 SHA／版次预解析、精修、切块和嵌入，仅供 Drafting；不进入 Vetting／Advisory 的对象、候选池或上下文。 |
| GCC、SL 技术范围，以及 2b 的 GCT | 按准确 SHA／版次预解析、精修、切块和嵌入，Vetting／Advisory 按项目实际采用及范围共用。GCT 保留 tender 角色；SL 是经过章节选择的容器。固定表示缓存生命周期，不表示本项目自动采用所有条款。 |
| 2b 的范围内项目文件、附录、Specification／项目 PRE及清单，2c 的项目邮件／纪要；图纸文件排除 | 每个比赛项目读取实际原件、实际采用声明和实际内容；不得继承上一项目的取值、条款采用决定或样板答案。图纸文件只做身份识别后排除，不解析其细节。 |
| 封面、资料目录、flysheet | 组成与身份元数据；不能当作合约义务正文或缺文件的唯一判断。 |
| 2d Appendix I review checklist and Comments report exemplar | The checklist defines review directions and may be included as instructions; score its coverage separately. Use the Comments report offline as the deliverable-format comparator. Do not upload, index, retrieve or include its sample findings in the same-task model input. Project facts, applicability and citations come from applicable 2b originals and adopted references. |
| 2e Advisory Q&A answers and flowchart | Use offline as the Advisory answer key and scoring reference. Do not upload, index, retrieve or include its answers in the same-question model input. |

本地资料包 48 个原件、6 个固定来源、4,684 个 PDF 物理页是容器清点数，不是比赛全部有效检索页数或全部审查对象数。范围内文件的内容、分页、版式、组成和采用版本可变化；这一事实不能推翻已明确排除的文件类别。

固定集合是所有模块预处理来源的并集：三份 NTT／SCT／SCC 标准模板进入 Drafting 所需处理，GCT／GCC／SL 按实际采用与范围进入 Vetting／Advisory。缓存或通用解析可复用，不混合应用候选池。

### 固定版本验收后持久化，完整处理链随包发布（2026-10-10 用户再次明确）

NTT 模板、GCT、SCT 模板、GCC、SCC 模板及 SL 技术部分是本轮固定预处理集合。先在本地调整解析代码、模型参数和必要的模型权重，对照原件确认文字、编辑状态、条款层级、坐标、图像、完整表格组和范围质量；通过对应验收后，按准确版本持久化并冻结。目标是质量合格的固定成果复用，不是每次提问、审阅、查看进度或服务重启时重新解析这些文件。当前局部实验不表示六来源已全部验收冻结。

持久化至少包括原件及实际字节身份、两路完整 raw／原生观察和资产、采用后的规范结构及采用依据、clause 层级与稳定定位、原图／完整跨页表组映射、范围及模块角色、文档切块与文档向量、词法检索准备结果，以及相应模型／参数／源码／依赖／质量收据和 generation 清单。未确认内容及 unknown 原样保留，不因持久化变为已验证。业务进程可把已准备的检索对象载入 RAM；冷启动也从持久成果恢复，不把“内存缓存未命中”解释为必须重跑 OCR 或文档 embedding。

| 变化 | 重新处理边界 |
| --- | --- |
| 问题或审阅目标变化，原件及处理配方不变 | 执行查询向量、范围内召回、query-specific rerank 和业务判断；复用原件解析、文档切块及文档向量，不重建固定资料。 |
| 文档切块或 embedding 配方变化 | 更新受影响的切块／文档索引；未受影响且身份完整匹配的原生／视觉解析成果继续复用，不因此重跑 OCR。 |
| 角色、项目采用、模块权限或范围变化 | 重建受影响的采用／范围视图及索引身份；保留原始完整解析。若既有成果不覆盖新增合法范围，才补齐该范围处理；范围外类别仍排除。 |
| 原件字节、parser 代码、OCR／布局／表格模型或解析参数变化 | 生成新的相关解析版本，再更新依赖成果。可以复用经完整身份核验的不受影响来源；不能仅凭相同文件名、旧页码或相似文字复用旧版定位。跨页表组及层级依赖作为完整单位处理。 |

2026-10-10 用户同时明确：**完整 OCR 链路必须一起打包上传超算，为黑客松中这些样板／标准文件换版提供应对措施。** 发布包同时携带已验收的固定解析／索引成果和完整可离线运行的处理能力：POI／OOXML、原生 PDF／表单与渲染工具及字体、Paddle 的 OCR／布局／表格完整链、MinerU 的完整第二路、必要辅助模型、权重及 processor／tokenizer、Linux／CUDA 依赖、已冻结配置、身份路由、范围识别、采用／质量门控、切块／embedding／索引构建及验收／回滚脚本。不以元素级 VLM 演示、预计算 JSON 或单一索引代替完整链；主模型 CUDA 优先，辅助层按本文当前设备分工规则执行。

比赛现场按冻结代码处理新数据是正常运行：核对新原件身份→识别类别／版次／实际范围与采用→用已验证配方生成候选成果→核验原文、结构、位置、完整表组、范围及索引→发布完整新 generation。无需变化的固定版本直接复用。SL 新版必须重新建立章节范围，不能沿用旧版物理页区间。新版本未过核验时保留局部 unknown／阻断依赖判断，不能把旧成果冒充新版本。旧原件、成果及失败收据保留作历史／回滚；旧版仅在仍被项目明确采用时作为该版证据使用。

本地调参、训练和代码修复／扫描发布的边界保持；超算现场运行已发布的 OCR／解析／索引任务不属于现场开发，不默认允许现场改码、临时换模型或未经验证调参。配置变更也须遵循已有配方身份与质量验证规则。发布验收须演练同版冷启动复用、真实变版重新处理、新版范围／定位核验、失败不覆盖旧完整成果，以及单卡阶段调度和恢复；准备发布包不表示已上传、扫描或通过 H800 实测。

来源完整性校验与解析是不同阶段。当前 actual-CAS-every-read、实际原件字节及业务查询前后 fresh-source 规则保持；完整字节校验不授权重跑 OCR、重做结构恢复或文档 embedding。按实际输入 SHA 绑定的纯计算准备可复用，不能缓存来源有效性 verdict。轻量任务进度与显式来源核验必须区分，进度读取不冒称本次已验证 fresh，也不能因查看进度反复准备整套来源。

正常 index／retrieve 的同一请求内部可复用第一次完整验证后得到的纯重构结果，但只存于该请求的私有 frame，返回值须与私有状态分离，每次 load 仍重新读取实际有界 public root 并核准确字节身份。frame 必须自己拥有完整 actual-CAS 校验会话：每个用到的实际对象首次完整读核、成功退出前完整重新哈希，root／revision alias／软件身份在退出复验；已有无关外层 CAS 会话时拒绝进入，不能把尚未结束的外层 rehash 当成当前请求已通过。退出拒绝须落在正常请求 failed journal 内，成功响应必须在所有退出守卫之后；不跨请求保存 verdict，不跳过完整向量／payload／seal 验证。独立 canonical snapshot／asset 的未 framed load 继续原边界，health须区分该能力与正常业务请求内的 frame，不能把重复计算省去说成省去来源校验。候选、完整隔离计时、主源码采纳及线上时延分别记录。

**业务证据与模型输入分层。** 完整raw／CAS、captureCompleteness、逐glyph定位／unknown清单及软件／来源校验声明保留在来源存储、验证和引用展示层，不因RAG只选少量hit而在每个成员的LLM提示中再次完整序列化。模型材料应独立投影，保留实际选中正文、完整条款／表组及必要条件／例外、明确来源身份／页／成员引用、采用与coverage限制、相关unknown和关系；源全文校验材料通过引用身份保留，不能冒充合约正文。同一来源的重复校验声明可以共享或生成有明确字段契约的摘要；不得删正文／语义限定、把unknown改成已核、失去完整组或削弱来源守卫。模型材料预算按实际序列化体积与模型输入核验，不能只计正文字符，也不以增超时掩盖巨型metadata。2026-10-11 Q1.6实际13,295,121字符提示已证实旧接缝不符合该分层；候选／回归／主采纳／真实问答分别报告，不以架构规则追认修复上线。

原件不修改。派生图、裁图、降质件和修订文本记录原件 SHA 与派生关系。源字节哈希 `sourceSha256`／`originalSourceSha256` 和文本＋结构的 canonical `sourceHash` 是两种身份，分别保存，不能互相替代。文本、结构、quality、角色、范围、模型或配方变化时产生相应新 revision／index／cache 身份。已生成的 rerank 分数随 query 改变，不能预缓存成通用项目事实。

上传文件需要身份路由层，这是用户已提出的整体方案要求：分别识别文件类别、标准／项目／事实／评价角色、版本与采用关系、竞争范围以及原生／扫描／混合区域。已知固定原件可用准确字节 SHA 验明；变更文件结合实际标题、编号结构、正文、页眉及资料包关系判断并保存依据。文件名是线索，无法充分确认的身份保留候选／unknown，不静默套用模板、上一项目值或 parser。具体路由接口和判断方法在上述调查完成后讨论确定。

文件内部也可能有多种内容身份。SCT 可含正文与不同附录；项目 PRE 可含要求、待填表单、技术图表和明确标注 `for illustration only` 的示例报告。保留其章节／附录／内容角色和位置；示例中的日期、进度、数值不自动变为本项目事实。这种局部示例不使整个范围内合约文件成为应排除的 2d／2e 评价答案。

样板项目采用 SL2022 August 2024，实发标准 PDF 为 April 2024；清单 enrollment 部分另有 SL2026 链接。三者分别记录，保留范围内版次不一致及具体核验限制，不能静默用最新版本覆盖历史合约。

## 已采纳的 OER 设计

以下是 Q1–Q8 已采纳决定，不重新作为选项询问；细节及当时理由见 [设计访谈](./vetting-ocr-embedding-rerank-grill-20261008.md)。

| 编号 | 执行要求 |
| --- | --- |
| Q1 | 原生 DOCX 继续 POI／原生结构；扫描区域执行两套完整解析，保存全部原始输出、assets 和分歧。一致或高 confidence 不是正确性证明。 |
| Q2 | 按原文件、近重复及派生家族分组，再划分开发／留出，再进行增强。记录历史暴露；历史样板不能冒称未见盲测。 |
| Q3 | 长结构单元＋短局部窗口双粒度索引，保留父条、条件、表头、cell/span、来源及顺序关系。 |
| Q4 | 窗口定位后结合完整结构上下文 rerank；同一 query、同一候选池比较最高窗口基线和结构复评。召回遗漏与排序损失分别归因。 |
| Q5 | Codex 对照真实原页制作代表性完整页／跨页组参考标注，记录全文、区域、读序、表格及跨页关系；标注前不从候选答案反推原文。 |
| Q6 | 建立必要证据集及冻结候选池分级相关性标签。正文、条件、例外和相反约定均可能相关；未知项不是负例。 |
| Q7 | 真实材料与明确标识的合成补充分别统计；合成变值／扫描压力测试不等于真正新来源泛化。 |
| Q8 | 在参考标注及文件级评价支持下，按区域／完整表格组接受规范输出；完整保留两套证据和采用依据。表格不逐格拼接，不按固定项目值、页码或 confidence 选真值。 |

完整解析候选为 PaddleOCR-VL-1.6＋PP-DocLayoutV3 和 MinerU 4.0.10 Standard。RapidOCR 保留现有基线；PP-StructureV3 可作传统参照，不增加第三个同级主候选。元素级 VLM 调用、检测到 table 或只有纯文本，不能当完整解析器已接入。

保存原始 artifact 的实际字节与 SHA，不只保存规范化 JSON：Paddle 页面 JSON、MinerU model／middle／structured content、图片及关联资源。缺失／截断、坐标变换不明、物理页映射不明或表头／跨页关系不明，局部标 unknown／incomplete；不能凭模型自评补为确定。

### GCC1.3 的目录／旁注／标题规则（2026-10-12 原件核准）

当前固定GCC的1.3（原PDF物理16页、印刷4页）明确："The index, marginal notes and headings in the General Conditions of Contract, Special Conditions of Contract and the Specification shall not be deemed to be part thereof or be taken into consideration in the interpretation or construction thereof." 该版SHA为 `d7d74db6d9aee390093b9e22bb30dccdbf3c0316d47635922109422278d161e7`。Root亲看完整原页，来源调查与图像收据保存在 `C:\Users\Administrator\.codex\local-state\consense-oer\gcc-editorial-scope-investigation-20261012\survey-01\scope-survey-terminal.json`（SHA `4403bfee8bdae2afb28d978c77dd1c9b35c23ce03ea3046ef821787e8a901b74`）；这是一条原件规则，不是新增业务猜测。

解析仍完整保存index／marginal notes／headings及来源位置，可用于结构导航和主题定位，但与规范性正文分开表达，不能单凭这些编辑性文字确定义务、解释正文或扩大适用范围。旁注与源显示的起始条款可记录为 `observed start association`，其完整主题跨度未核时保持unknown；不按最近正文、下个旁注或列宽自动赋法律owner／scope。正文的编号、嵌套子项、跨页尾段、provided／notwithstanding、条件／例外及引用按原件自己的完整单元保全。

上述规则绑定本版GCC及项目实际采用，不能仅凭文件名或相似版式继承到新版本；也不能据此把NTT／SCT的起草指导说明或其他明确条件注一律判为同类旁注。各文件的规范性角色由原件声明与实际采用确认，guidance的内容作用范围继续按已核条款树／明确引用／表格关系判断。23组旁注的源调查完成不等于正常parser已实现完整nested树或法律范围验收。

### Q10：首版图像／表格返回的能力边界

用户采纳 Q10=A，并说明文字用于表征目标图片／表格的相关性，先确保给用户返回正确的图片／表格。首版保存实际原件图像、可读文字、标题／caption、所属条款／表组及位置，使文字命中能够回到对应 artifact。返回须验证来源文件／版本、原页或原生结构位置、完整相关区域和跨页表组映射；相似文字不能链接到别的图或表。

首版不将流程箭头、图形连接或局部修改指向的自动推断作为已支持能力。没有可靠关系证据时，不用图像标签推导关系性结论；可展示原图供查阅，并局部说明无法确认的判断。既有条款层级、表头／cell/span／续表关联、完整双解析和表组采用规则继续有效；A 不等于放弃表格结构或来源定位。文字描述不是原图／表格的替代证据。

PDF 可抽文字不自动属于可靠原生正文。2026-10-09 的 2b 调查发现 APU 全部 20 页同时有全页扫描图像和 `Tr=3` 不可见搜索文字层，其中含错词／乱码；保留该文字层的原始来源与图像证据，并按扫描区域规则对照恢复，不能据“文字数足够”跳过正文或将隐藏文字层称为已验真的原生文字。PDF `/Rotate` 与页面实际文字／图纸朝向也分别记录，原图方向及坐标变换须可追溯。

PDF 身份与正文调查同时检查 page content、AcroForm field tree 和 per-page widget／appearance。本包 GCT 的项目名、合同号等可见填充值来自表单 appearance，普通文字抽取会遗漏；同类字段的一处 null 不能证明整份文件没有合同号。保留每种表示、字段／widget 关系、显示位置和冲突，不为解析便利修改或 flatten 原件。固定 GCT 的预处理只绑定当前实际字节，项目值或表单状态变化时重新产生来源身份。

非扫描／混合 PDF 的实施路线为原生文字与页面视觉结构联合解析：保留原生字框及表单表示，结合页图布局／读序／表格关系，按区域恢复或校验文字。可靠可见原生文字优先；扫描区域继续完整双解析；分歧、坐标变换及完整表组接受按既定证据规则保存。详细方案和当前页级 fallback 的实现差距见 [技术选型](./vetting-layout-stack-selection-20261008.md) 的“原生及混合 PDF 的文字层与视觉结构联合解析”；这是实施细化，不能写成联合产线已接通或已验收。

DOCX 的 XML table 可能承载条款排版、表单、目录或真正数据表，不能按 `w:tbl` 数量一律套用“第一行是表头”的策略。2b NTT 代表原页显示无可见边框的条款排版表，SCT 则混合正文、附录及填表；这些实际结构分别保留。DOCX `docProps/app.xml` 的 Pages 是缓存属性，本轮 LibreOffice 派生分页已与它不同；原件引用使用稳定的段落／表格／cell 身份，派生视觉页另绑定 renderer、字体及配置身份，不冒称 Word 原件权威分页。

用户随后明确要求将 DOCX 打印／渲染为 PDF，执行两套视觉解析并结合 POI 验证。这是已授权的验证路径：原件只读，现有同源派生 PDF 可在核验哈希后复用，保留 renderer／字体／配置身份；Paddle／MinerU 接收相同完整页或完整跨页组，POI 原生结构与两套视觉结果事后对照。POI 结果、参考标注和候选答案不进入视觉模型输入。保留三路差异并对照原件判断，不多数表决，也不自动用 OCR 覆盖原生正文；完整表组采用及 unknown 规则继续有效。该验证可以检验 POI 结构覆盖和视觉呈现，但派生分页不是 Word 原件权威分页，三路一致也不自动证明法律语义或全文准确率已通过。

首轮真实验证已完成，见 [DOCX 双视觉＋POI 实测](./testing/docx-poi-dual-visual-validation-20261009.md)：6 份全量 POI、11 个同源完整视觉页。两套视觉输出共同丢失标题 RSE 的删除状态，而 POI 保存了局部 strike；因此原生编辑状态和 OCR 一致性必须分别记录。SCT 的待填空栏、图中遮黑数据和模型漏读是不同状态，不合并成统一空值。星号／勾号／否定词／选择连接词／字段角色均可能影响义务及适用关系，不能当普通拼词自动修正。视觉图组返回须关联原图、独立标题、所属父条和来源位置，单独 crop 不包含标题时不能冒称完整图组。本轮关键点对照不是全文 gold／新来源留出，单页运行不追认自动跨页组关系，完整表组规则保持。

2026-10-09 用户进一步纠正模型选型的主证据范围：**GCC、GCT、SL 技术部分及 2b 文件夹示例中的原始 PDF**。DOCX 打印成 PDF 的双轨试验仍有价值，但不能据它宣布原始 PDF 的 Paddle／MinerU 胜负或替代真正 PDF 的布局质量核验。已完成上述原始 PDF 的 23 个完整风险页、14 份原件、两路 BF16 实跑和每路四页 FP32 控制，见 [原始 PDF 实测](./testing/original-pdf-dual-parser-bf16-validation-20261009.md)。这不是全部资料逐页验收或生产选型已上线。

本轮支持的工程优先级是先建设 Paddle 骨干、完整保留 MinerU 第二路，并按实际原件／区域／完整表组核验采用；SL AMR 三页状态表的 MinerU 候选明显保留得更好，不能用 Paddle 全局优先覆盖它。该建议不撤回扫描双解析，不按本题固定页码／值选答案。两路共同丢失的删除状态、空槽及编号前缀须局部恢复或标 unknown；相同答案、空框字形计数、confidence 与更快耗时均不证明结构正确。原图内相关性文字与完整资产映射仍须实现 Q10=A 的真实检索／返回验收。

16 位推理首先采用固定 checkpoint 原生支持的 BF16，不能将 BF16 结果冒称 FP16 通过。Paddle native BF16 应遵循 vendor 的 `visual`／`mlp_AR` FP32 保留策略并核验实际模块 dtype；MinerU 本轮为全 VLM BF16。四页精度对照不外推到全部资料；精度、attention、DPI、batch 和输出预算分别变更、分别记录。参数字节下降不证明完整峰值减半；本机 GPU 实验仍需串行和退出后释放。

质量标注由 Codex 执行并注明执行者；`humanConfirmed` 继续只表示真人确认。局部未知暂停依赖该证据的判断，可靠部分继续；只有无法界定缺失范围时整份结果才标不完整。规范输出选择、OCR 字符质量、结构质量、检索相关性和法律判断是分开的验收层次。

2026-10-09 用户要求评估 OCR 训练难度和改进方法。当前实施建议按误差阶段推进：原生／表单／编辑态保真与完整组门控→布局／裁块校准及同型号布局 pilot→crop 完整但 raw response 仍错误的识别／表格微调→完整 parser 与来源回取回归。先做零步导出重载及极小训练兼容试验，再扩大标注，不将约 1B 的参数规模直接等同于当前 trainer／导出已兼容。PP-DocLayoutV3 有官方同型号训练与导出；Paddle VL1.6、MinerU 2605-Pro 的现有训练框架／部署通路均须当前 checkpoint 实跑验证。原件拼写、空槽、删除线和表头归属作为不同监督目标，语言润色不能修改证据。现有 23 页／37 关键检查只作暴露过的开发回归，完整 gold 与新来源泛化仍待完成。具体证据、训练建议和未验证门槛见 [SL/OCR 模型调整](./sl-clause-hierarchy-and-model-adaptation.md)及其三份训练研究；“未训练、未替换模型或切换在线配置”仅为当时研究快照。2026-10-11 MinerU已完成两轮fresh-base各20更新的LoRA质量pilot，五项同输入任务未见识别收益；Paddle已完成首轮20次更新／60次完整页前向的LoRA质量pilot，SL三页训练家族测到结构与文字匹配改善，独立盲测及完整解析／业务质量仍未通过；embedding／rerank权重更新仍为0，训练后权重未上线。实际收据、质量及后续原件监督以 [handoff 顶部当前状态](./HANDOFF-ocr-embedding-rerank-20261008.md) 和 [训练质量计划](../tools/oer_training/QUALITY-PLAN-20261010.md) 为准，历史快照不覆盖当前状态。

## 配方、资源与实际完成标准

2026-10-10 native实施补充：DOCX准确原生锚使用实际source SHA、partName／part SHA、Clark nodePath与所选UTF16通道。原生观察／public transport无固有PDF物理页与原页bbox；派生renderer视觉映射单独核验，未实现时明确unavailable，不用P0/P1或假原图绕过扫描门控。完整raw package／observer／parts／tokens／table inventory留在实际CAS，public采用与源身份保持版本／seal绑定，索引前与持久metadata读取／query后仍核实际bytes。删除部分native convenience标记不能使仍声明native版本／typed ref的payload降级为legacy。

当前public单snapshot上限16,777,216bytes。2026-10-10新增原生document collection：一份文件登记一个root，按完整采用结构单元／原表组分批，root和每批均保持该上限；完整单元超限仍拒绝，不能删除blank／nested、切开原表组或升高cap。reference／adoption的实际语义范围、scope／sourceOrder／unknown和未验rendering继续传递，跨批关系绑定完整CAS header。所有root／batch／持久index读取与query后仍逐次复验实际完整CAS，无validation cache或读时修复；批次不是独立document，DB和Session身份继续以整源root绑定。源码／fixture或真实BGE契约样本不当全文接通，真实PRE采用与完整容量仍未验证。当前证据见 [collection契约](./testing/oer-native-document-collection-20261010.md)、[消费者与实际BGE](./testing/oer-native-collection-consumer-validation-20261010.md)及[Java接入](./testing/oer-native-collection-java-20261010.md)；单snapshot历史见 [Python消费者记录](./testing/oer-native-python-consumer-implementation-20261010.md)及[transport记录](./testing/oer-native-cas-public-transport-implementation-20261010.md)。

模型、依赖、配置及实际 tokenizer 绑定固定版本，服务运行采用本地已下载权重。当前 embedding 为 `BAAI/bge-m3` revision `5617a9f61b028005a4858fdac845db406aefb181`；reranker 为 `BAAI/bge-reranker-v2-m3` revision `953dc6f6f85a1b2dbfca4c34a2796e7dde08d41e`。

短窗口既有配方为 512 tokens／64 overlap；显式 `dual-structure-v1` 初始实验配方将结构 embedding 与结构 rerank 分别设为 2,048 tokens。它们是独立参数，不是最终优选成绩或模型官方最大预算。模型 loader 和 tokenizer guard 必须覆盖所用最大配方，记录实际 token 计数／完整输入，超预算按有来源映射的结构分组；静默截断不算成功。结构分组完整覆盖不自动证明义务和例外被模型联合理解。

新双粒度契约为 `source-bound-dual-granularity-structure-results-v1`／signature v4，使用新索引。既有 `windows-v1`／v3 作为可复现基线保留；旧缓存兼容证明只对准确绑定的源码及配方有效，不能扩大证明或重贴新内容。来源顺序依据实际原件／规范请求顺序，随机 ID 排序不是物理读序。

当前工作机为 Windows／RTX A4000 16GB。2026-10-09 初次核查约 12.6GB 显存占用时优先执行独立 CPU FP32 实验，这是历史基线；2026-10-10 的正式模型入口按上方 CUDA 规则执行，保持现有 GPU 和其他 WSL 业务。历史 4060 8GB 是另一环境，不再当当前设备。比赛硬件按用户报告的 1×H800 80GB、27 vCPU、250GB RAM、650GB 高性能＋1250GB 通用存储规划；部署前再测真实模型共驻峰值。历史 CPU 时间不代表 CUDA／H800 性能。

2026-10-09 用户再次明确总显存预算仅上述单卡80GB，并进一步确认模型卸载／加载可控，要求同时考虑权重读入VRAM耗时。按整批／阶段调度规划，不能以所有模型同时常驻或每页切换大LLM为前提；扫描全面双解析及完整表组采用规则保持。赛方实际约120B MoE的名称、量化与推理引擎尚未确认，不能把激活参数用于估驻留或把候选规格冒充已选模型。RAM保留兼容权重副本的暖回迁、冷加载、模型ready及首次prefill分别测量；250GB RAM缓存可行性也须完整host峰值支持。具体建议及示例算术见[H800混合解析／切换设计补充](./vetting-h800-moe-plan-20261004.md)，该设计尚未部署或完成融合/H800验证。

用户随后强调内存和高速盘资源已给定：250GB RAM、650GB高性能存储及1250GB普通存储是明确规划输入，无需反复索要。工程默认方向采用RAM兼容量化权重热缓存＋本地高速盘备用，按整批让出／恢复VRAM；实际引擎确认后的缓存兼容、带宽与host峰值测试是实现验收，不是要求用户再次提供已有硬件配置。热缓存、范围和原始产物存储仍由同一赛方节点承担。

同日后续显存调查确认主要可定位占用为本项目 Bonsai llama-server，而非已证明的 WSL OCR 占用。用户明确要求仅将 Bonsai 清出显存、其他不动、代码不删：已仅停止准确绑定的 Bonsai 进程并关闭本地 Model.Enabled，保留代码、引擎、权重、历史配置与其他服务。当前为临时抑制，后续执行不得擅自重新加载 Bonsai；显存快照及保全核查见 handoff 和本机停止收据。释放显存不等于 CPU 试验入口已迁移 GPU，GPU 依赖／精度／完整峰值及质量须独立验证。

质量优先；先降低并发／batch、分阶段串行及必要卸载。量化、降分辨率、截断和关闭模块作为分别记录的消融，不混入原始精度基线。MinerU 默认 llama-cpp Q8 与 raw FP32／FP16 是不同实验，不能换了精度仍写原始基线。模型调整是 SL 实施工作的一部分：按错误归因校准解析、embedding 和 rerank 的各自配方；残留系统性问题及合适标注支持时进行目标模型微调，记录新权重身份和独立验证。是否必须更新权重由实际对照决定，不能用资料相似或数量大直接证明某种微调已有效。

运行服务使用仓库启动脚本，保存进程路径、启动时间、配置、端口及健康收据。只操作已验证属于本项目的服务；保留旧配置／原件／失败证据用于恢复。密钥放运行环境或忽略的本地配置，文档、日志和提交不写实际密钥。

交付陈述分别提供：依赖安装／文件哈希、真实模型推理、原页文字／结构、范围筛选、必要证据召回、同池排序及最终应用调用的证据。单元测试、HTTP 200、缓存命中、平均 confidence 或 benchmark overall 各说明各自事实，不替代业务验收。尚未运行或核验的步骤明确列为未完成，不把计划写成成果。

2026-10-10 用户补充验收要求：本地解析、切块、检索参数及按残差必要的模型微调收敛后，使用赛方提供的问题样本执行真实 Advisory 问答，并执行真实 Vetting 结构化报告测试。每轮冻结原件／问题／参考版本、模型／配置／源码身份，逐题记录实际回答、必要证据覆盖、引用原文／原图／完整表组、条件与例外的忠实性及缺证时的处理；报告另核对字段、发现／分类／依据／来源地址及完整性。2d／2e 标准答案只供隔离评分，禁止进入同题解析、索引、检索上下文或模型提示；用过的题注明开发暴露，不能称盲测。契约测试与真实业务测试分开，不因测试通过宣称已经微调权重或覆盖全部赛题。尚未准备好真实链路时，先补齐工程与来源门控，验收要求持续有效。

## 接手检查

1. 读取本文及 handoff 最新进度；按已确认 scope 准备原件和 source manifest。
2. 复核原件、模型、配方及范围 identity；SL 新版建立新章节清单；范围外材料缺席直接忽略，不请求补齐。
3. 当前调查、业务取舍及共享理解已确认，读取 [调查汇总](./oer-source-layout-and-routing-investigation-20261009.md) 的覆盖限制及 [整体收敛稿](./vetting-ocr-embedding-rerank-grill-20261008.md)，按方案执行；保留现有草稿和实验，不重启已答选择题，不把方案认可写成全链质量验收完成。
4. 方案确定后继续用独立运行环境与新索引验证范围内真实资料；依据原件标注分别评价解析、候选召回和同池排序，完整保留双输出、实际输入、引用映射和失败，并更新 handoff 后进行必要接入。

本文件持久化规则，不自行授权对外发送题包、推送代码、合并或切换比赛生产环境；这些动作仍按用户在会话中的明确授权执行。

## 2026-10-14 Strata IQ3_S 本机独立部署测试

用户已授权IQ3部署测试并要求继续，已在忽略目录`.local/strata-iq3s-20261014`完成安装及真实调用。实际可共存配方为原版Flash-Next GSQ-RCO IQ3_S、262144总窗、INT8 KV streaming、MTP4、单请求、vision关、tail-skip0、28GiB CPU专家预算。全专家RAM及36GiB配置因Windows提交余量不足，仅加载后安全停止；没有改变全局分页文件或终止原任务。制品155项校验通过；4087／32757／131064／249987四档合成输入均精确计数、cache0、五字段JSON正确及stop。250083输入＋512输出为28.5 TG、1151.7 PP、TTFT217.399秒；短输入512输出为24.9 TG／TTFT2.049秒。

普通配置重启和短smoke再次通过。测试后已停止Strata，为正在等待≥9728MiB显存的OER训练让出资源；停止后NVML空闲13803MiB，原Java／固定检索PID及创建时间相同。保留按需起停，未切换ConSense业务入口、未接原件／RAG业务、未训练／发布或正式采用新模型。完整证据、失败保留及起停见[本机部署测试](./research/strata-iq3s-local-deployment-test-20261014.md)。本条仅补充独立LLM测试，不覆盖文首并行解析／语义训练状态及原质量门。

<!-- deepseek-v4-flash-h800-research-20261016:start -->
## 2026-10-16 DeepSeek V4 Flash 单H800容量、速度与ConSense接线研究

用户要求调查V4 Flash能否用于H800，并确保ConSense可运行，补充评估prefill、生成与切换。结论与固定版本证据见[专项研究](research/deepseek-v4-flash-h800-feasibility-20261016.md)：正式0731约2bit EXL3全GPU是速度候选，近原精度MXFP4专家CPU/GPU混合为对照；原发完整权重不能全驻单卡。前者Hopper有源码支持但H800峰值及量化业务质量未验；后者CPU专家prefill可能使完整输入等待几十分钟。模型版本、原发/转换精度及V4.1/API别名漂移严格区分。

本轮仅网络/源码研究、容量/时间算术和隔离snapshot的154项既有本地契约检查（全部通过）；无真实V4调用、权重下载、目标H800或业务验收。ConSense尚需正确token/template观察、聊天与embedding路由、Drafting完整输出预算，以及Advisory10分钟/Chat20分钟等实际时限闭合；prefill、reasoning/final、cold/warm、阶段释放及整任务耗时分别测量。不采用新模型、不改代码/运行配置、活动服务/DB/索引或既有来源质量门；最新OER/Qwen共驻研究保持原候选身份，不继承其容量给DeepSeek。
<!-- deepseek-v4-flash-h800-research-20261016:end -->

<!-- drafting-I23-budget-amendment-20261016:start -->
## 2026-10-16 Drafting I23 对照预算已获直接用户批准

用户明确答复“调整到66次，继续两模型对照和稳定性验证”。沿用原全局账，现生成硬限66次／2162688声明tokens、每次最多32768；非生成输入计数上限10个不同指纹，同指纹不重发。61次终态／7次计数为已保留基线；不新开空账。先M2.7／准确M3.1同包开发对照，再由全关键门接受的候选做原四题＋已知NTT回归R01的三次冻结验证，逐次root准入，失败停止下游。授权回执及执行方案见[对比实验文档](specs/drafting-compact-contract-comparison-20261016.md)第14节和忽略目录I23/budget-approved.json。

本条只调整已有Drafting API实验有限预算，不覆盖其他OER任务、来源规则、私有期望隔离或任何完整图谱／真实编辑／27B/H800／产品验收；不改活动服务、DB、GPU/WSL、索引或部署，不自动push/PR。
<!-- drafting-I23-budget-amendment-20261016:end -->

<!-- drafting-I24-node-records-offline-20261016:start -->
**Drafting I24已完成有限离线证明，未新增模型成绩。** 浅层NDJSON节点经显式引用组装回不变candidate-use-v1；作者25正/41拒/16旧图往返，最终独审26正/41拒/0 Must。三题开发及五题验证预览保原源和判据，原始reader保provider身份/内容和旧whole-JSON诊断，不修旧输出。全账仍63生成／9估算，现有效帽66／2162688／count10；新probe＋三次验证的67／2195456／count11精确差额提案待用户答复，未据提案调用。详见[实验文档第16节](specs/drafting-compact-contract-comparison-20261016.md)。本项0API/count，不覆盖其他OER工作、活动系统边界或完整图谱/27B/产品未验收状态。
<!-- drafting-I24-node-records-offline-20261016:end -->

<!-- drafting-I24-budget-approved-20261016:start -->
**I24预算新直接批准：** 用户已答复“调整到67次／11次估算，继续M3.1探测和稳定性验证”，取代上一条待答复状态。现有效67生成／2195456声明tokens／count11，每次最多32768；原63生成/9估算全保。实际授权在I24/budget-approved.json且load_budget已通过；先完成最后接线独审，再由root逐次准入1次M3.1开发probe及通过后的3次冻结五题验证，失败停止、不自动重试。见[实验文档第17节](specs/drafting-compact-contract-comparison-20261016.md)。不授模型准确性、稳定性或完整图谱通过，不改变其他OER和活动系统边界。
<!-- drafting-I24-budget-approved-20261016:end -->

<!-- drafting-I24-development-accepted-20261016:start -->
**I24真实开发候选全门通过，稳定性未授：** 第64次准确M3.1原样NDJSON、三题旧图/逆向、独立源审和原13场景（6+4+3）及依赖失效闭包全过；独立前提与initial12同时保住，旧正确保持。selection已冻，仍只一次暴露开发样本。全账64终态/2097152声明tokens、count11（dev4183/val6007），余3次生成；五题三次尚未执行。审查制品在途漂移已按原准入SHA精确恢复留证，模型请求/来源/输出不变、未重发，采用32检查/0Must。详见[实验第18节](specs/drafting-compact-contract-comparison-20261016.md)。其他OER/活动系统与完整图谱/27B/产品边界保持。
<!-- drafting-I24-development-accepted-20261016:end -->

<!-- drafting-I24-validation-r1-accepted-20261016:start -->
**Drafting I24首轮五题全门通过，第二轮运行中：** 同原r1在显式独审的V3两行磁盘restore修复后，原18/18及额外4/4、源审/独立依赖全部通过；原V2四次_ports机制错误及所有旧失败完整保留，未重发模型。现独立验证仅1/3通过，第66次同请求r2在运行，余1次生成/count11；不授稳定或全图/27B/产品通过。详见[实验第19节](specs/drafting-compact-contract-comparison-20261016.md)。其他OER/活动系统边界保持。
<!-- drafting-I24-validation-r1-accepted-20261016:end -->

<!-- drafting-I24-final-closed-failure-20261016:start -->
**Drafting I24最终：稳定门失败，Goal未完成。** 同五题三独立会话仅2/3全关键通过；r3 NTT将combined/foundation合为一个bool，保39/G1a/reduced/initial12正确但缺独立依赖。原54预定中48实际通过、6因无法绑定未执行；额外20/20另列，不能删题换绿。全账67终态/2195456声明/11count、余额及pending/lease皆0，停止新API/count；原V2机制错误和所有旧失败保留，未complete。详见[实验第20节](specs/drafting-compact-contract-comparison-20261016.md)。其他OER/活动系统及完整图谱/27B/产品边界保持。
<!-- drafting-I24-final-closed-failure-20261016:end -->

<!-- drafting-I26-independent-investigation-20261016:start -->
**Drafting I26独立调查已闭合，0新API/count：** 干净上下文主调查核原4次＋7历史代表，18旧图身份保持；原子边界/分类例外是优先待验证解释，不能断言内部出错时点。保存的错误R01经I25冻结仍错；values/predicates分工需共享已确认事实/事项/单位，39与12角色不能只靠类型核。优先最小单阶段提示边界对照，再决定分阶段；所有新方案未准入，67/11余额0、旧2/3失败/Goal未完成保持。见[实验第21节](specs/drafting-compact-contract-comparison-20261016.md)。其他OER/活动系统边界不变。
<!-- drafting-I26-independent-investigation-20261016:end -->
