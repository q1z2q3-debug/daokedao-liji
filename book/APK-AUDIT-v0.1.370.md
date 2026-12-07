# 礼记 APK 回归审计 · v0.1.370

- 时间：2026-12-07 14:17
- 包：`daokedao-liji-v0.1.370.apk`（31.5 MB / 33,015,918 B / sha256 `84a01e1956fbc1ed1263765b97f1237903d740a3cae10051af0557c25fc944a5`）
- 结果：**七门 1/1 PASS**

| 门 | 证据 |
|---|---|
| 1 清单 | package `com.runze.daokedaoliji`；versionCode 1370；versionName 0.1.370；label「润泽说 道可道之礼记」；launchable `…MainActivity`；minSdk 21 / targetSdk 35 |
| 2 版本 | 包内 0.1.370 == 书库 VERSION 0.1.370 |
| 3 签名 | `runze-release` 统一证书 SHA-256 `ab46bead699bce9a355b4b989f8c1ec0b78f5ba13d36f802c9b1facfc74f84ea`；v1/v2/v3 全 true；`zipalign -c -v 4` 通过 |
| 4 权限与字体 | `<uses-permission>` 0 条；`assets/fonts/serif-400.woff2` 1,648,440 B、`serif-700.woff2` 1,741,852 B 在包内 |
| 5 断链 | 包内 `assets/**/*.html` 共 2642 课页，内部 href/src 逐条解析，0 缺失 |
| 6 校验与二维码 | 总站 `docs/apk/SHA256SUMS.txt` 礼记行哈希一致；`assets/apk-qr/liji.png` 解码 == `https://github.com/q1z2q3-debug/daokedao-liji/releases/download/apk-v0.1.370/daokedao-liji-v0.1.370.apk` |
| 7 线上 | HEAD 200，`application/vnd.android.package-archive`，content-length 33,015,918 与本地一致 |

附：Release `apk-v0.1.370` 资产同名同体积；dex 占位符（`__PACKAGE__` / `__PAPER__` / `__APP_NAME__`）字符串计 0，含 `com/runze/daokedaoliji/MainActivity`。
