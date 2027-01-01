# 已验证的原始候选（迁移前）

Flutter AOT/ARM64 fixture 实际 OCR 0→7→7×→7×8→56，47帧；350×620→1200×800→700×1240 (2×)，正常退出。真实 UTM ARM64 headless 正式 AppManager 签名、沙箱、真实 IPC/WindowManager 实际 backing 7×8=56；700×1240→2560×1608→700×1240，退出0。

同一签名候选还在真实 UTM 2× virgl GPU 合成桌面中实际首帧，并由用户现场观看。随后恢复正式桌面，8个正式SAP和系统二进制哈希、停机期间正式数据元信息保持不变。

上述是迁移前证据：本独立工程需由共享 Flutter runner 重新构建、复验，不将过去测试当作新工程的验收。原型为软件渲染、单View、主鼠标按钮，不支持原生桌面 plugins/IME/clipboard。正式发行还需审计预编译引擎供应链、许可；测试签名仅独立临时信任。

![迁移前 UTM headless 实际窗口 backing：56](evidence/native-result.png)
