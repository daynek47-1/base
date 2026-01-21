# 15 Two-Line 'Kitchen Sink' Layouts

## 1. Standard Balanced
**Legend:**
`Line 1: [ProxyH][Count][HistH][Bonus]/[Total][RunH][Run%] [Status] ⏱️[Elapsed]/[Total] 👷[Worker]
Line 2:    💾[Sys] 📊[Stats] ⚡[Net] ❌[Err] 🌐[URL]`

```text
🔴026💚040/050🔴034% ✅DONE ⏱️05:42/26m 👷03
   💾573MB 🖥️48% 📊09/17 ⚡01.8↑/03.3 🚀04.2/s ❌1 🌐ijoker88au.com
🟢078🟡041/050🟡073% ⛔E503 ⏱️02:05/84m 👷09
   💾905MB 🖥️06% 📊57/21 ⚡05.5↑/04.7 🚀02.8/s ❌1 🌐google.com
🟡009🟡016/050🔴011% ⛔E404 ⏱️00:55/26m 👷02
   💾108MB 🖥️88% 📊01/08 ⚡08.0↑/04.0 🚀02.2/s ❌3 🌐example.org
🟢132🟡007/050🔴009% ✅DONE ⏱️02:45/94m 👷03
   💾538MB 🖥️42% 📊13/119 ⚡05.3↑/04.0 🚀08.4/s ❌1 🌐api.service.net
🟢117💚005/050💚097% ✅DONE ⏱️00:04/88m 👷03
   💾103MB 🖥️60% 📊114/03 ⚡06.5↑/03.0 🚀07.2/s ❌4 🌐very-long-domain-name-test.co.uk
```

## 2. URL Dominant
**Legend:**
`Line 1: [ProxyH][Count][HistH][Bonus]/[Total][RunH][Run%] [Status] 🌐[URL]
Line 2:    [All Metrics Consolidated]`

```text
🔴026💚040/050🔴034% ✅DONE 🌐ijoker88au.com
   ⏱️05:42/26m 💾573MB 🖥️48% 📊09/17 ⚡01.8↑/03.3 🚀04.2/s ❌1 👷03
🟢078🟡041/050🟡073% ⛔E503 🌐google.com
   ⏱️02:05/84m 💾905MB 🖥️06% 📊57/21 ⚡05.5↑/04.7 🚀02.8/s ❌1 👷09
🟡009🟡016/050🔴011% ⛔E404 🌐example.org
   ⏱️00:55/26m 💾108MB 🖥️88% 📊01/08 ⚡08.0↑/04.0 🚀02.2/s ❌3 👷02
🟢132🟡007/050🔴009% ✅DONE 🌐api.service.net
   ⏱️02:45/94m 💾538MB 🖥️42% 📊13/119 ⚡05.3↑/04.0 🚀08.4/s ❌1 👷03
🟢117💚005/050💚097% ✅DONE 🌐very-long-domain-name-test.co.uk
   ⏱️00:04/88m 💾103MB 🖥️60% 📊114/03 ⚡06.5↑/03.0 🚀07.2/s ❌4 👷03
```

## 3. Error Focus
**Legend:**
`Line 1: [ProxyH][Count][HistH][Bonus]/[Total][RunH][Run%] ❌[Err] ⛔[Fail] [Status]
Line 2:    [Metrics] 🌐[URL]`

```text
🔴026💚040/050🔴034% ❌1 ⛔17 ✅DONE
   ⏱️05:42 💾573MB 🖥️48% ⚡01.8↑/03.3 🚀04.2/s 👷03 📊09 🌐ijoker88au.com
🟢078🟡041/050🟡073% ❌1 ⛔21 ⛔E503
   ⏱️02:05 💾905MB 🖥️06% ⚡05.5↑/04.7 🚀02.8/s 👷09 📊57 🌐google.com
🟡009🟡016/050🔴011% ❌3 ⛔08 ⛔E404
   ⏱️00:55 💾108MB 🖥️88% ⚡08.0↑/04.0 🚀02.2/s 👷02 📊01 🌐example.org
🟢132🟡007/050🔴009% ❌1 ⛔119 ✅DONE
   ⏱️02:45 💾538MB 🖥️42% ⚡05.3↑/04.0 🚀08.4/s 👷03 📊13 🌐api.service.net
🟢117💚005/050💚097% ❌4 ⛔03 ✅DONE
   ⏱️00:04 💾103MB 🖥️60% ⚡06.5↑/03.0 🚀07.2/s 👷03 📊114 🌐very-long-domain-name-test.co.uk
```

## 4. Network Stack
**Legend:**
`Line 1: [ProxyH][Count][HistH][Bonus]/[Total][RunH][Run%] ⚡[Lat] 🚀[Thru]
Line 2:    [Status] [Stats] [Sys] 🌐[URL]`

```text
🔴026💚040/050🔴034% ⚡01.8↑/03.3 🚀04.2/s
   ✅DONE 📊09/17 💾573MB 🖥️48% ❌1 ⏱️05:42 👷03 🌐ijoker88au.com
🟢078🟡041/050🟡073% ⚡05.5↑/04.7 🚀02.8/s
   ⛔E503 📊57/21 💾905MB 🖥️06% ❌1 ⏱️02:05 👷09 🌐google.com
🟡009🟡016/050🔴011% ⚡08.0↑/04.0 🚀02.2/s
   ⛔E404 📊01/08 💾108MB 🖥️88% ❌3 ⏱️00:55 👷02 🌐example.org
🟢132🟡007/050🔴009% ⚡05.3↑/04.0 🚀08.4/s
   ✅DONE 📊13/119 💾538MB 🖥️42% ❌1 ⏱️02:45 👷03 🌐api.service.net
🟢117💚005/050💚097% ⚡06.5↑/03.0 🚀07.2/s
   ✅DONE 📊114/03 💾103MB 🖥️60% ❌4 ⏱️00:04 👷03 🌐very-long-domain-name-test.co.uk
```

## 5. Resource Watch
**Legend:**
`Line 1: [ProxyH][Count][HistH][Bonus]/[Total][RunH][Run%] 💾[Mem] 🖥️[CPU]
Line 2:    [Net] [Stats] [Status] 🌐[URL]`

```text
🔴026💚040/050🔴034% 💾573MB 🖥️48%
   ⚡01.8↑/03.3 🚀04.2/s 📊09/17 ❌1 ✅DONE ⏱️05:42 👷03 🌐ijoker88au.com
🟢078🟡041/050🟡073% 💾905MB 🖥️06%
   ⚡05.5↑/04.7 🚀02.8/s 📊57/21 ❌1 ⛔E503 ⏱️02:05 👷09 🌐google.com
🟡009🟡016/050🔴011% 💾108MB 🖥️88%
   ⚡08.0↑/04.0 🚀02.2/s 📊01/08 ❌3 ⛔E404 ⏱️00:55 👷02 🌐example.org
🟢132🟡007/050🔴009% 💾538MB 🖥️42%
   ⚡05.3↑/04.0 🚀08.4/s 📊13/119 ❌1 ✅DONE ⏱️02:45 👷03 🌐api.service.net
🟢117💚005/050💚097% 💾103MB 🖥️60%
   ⚡06.5↑/03.0 🚀07.2/s 📊114/03 ❌4 ✅DONE ⏱️00:04 👷03 🌐very-long-domain-name-test.co.uk
```

## 6. Time Keeper
**Legend:**
`Line 1: [ProxyH][Count][HistH][Bonus]/[Total][RunH][Run%] ⏱️[Elapsed]/[Total]
Line 2:    [Detailed Stats] 🌐[URL]`

```text
🔴026💚040/050🔴034% ⏱️05:42/26m
   👷03 ⚡01.8 🚀04.2/s 📊09/17 ❌1 💾573MB 🖥️48% ✅DONE 🌐ijoker88au.com
🟢078🟡041/050🟡073% ⏱️02:05/84m
   👷09 ⚡05.5 🚀02.8/s 📊57/21 ❌1 💾905MB 🖥️06% ⛔E503 🌐google.com
🟡009🟡016/050🔴011% ⏱️00:55/26m
   👷02 ⚡08.0 🚀02.2/s 📊01/08 ❌3 💾108MB 🖥️88% ⛔E404 🌐example.org
🟢132🟡007/050🔴009% ⏱️02:45/94m
   👷03 ⚡05.3 🚀08.4/s 📊13/119 ❌1 💾538MB 🖥️42% ✅DONE 🌐api.service.net
🟢117💚005/050💚097% ⏱️00:04/88m
   👷03 ⚡06.5 🚀07.2/s 📊114/03 ❌4 💾103MB 🖥️60% ✅DONE 🌐very-long-domain-name-test.co.uk
```

## 7. Worker First
**Legend:**
`Line 1: [ProxyH][Count][HistH][Bonus]/[Total][RunH][Run%] 👷[Worker] [Status]
Line 2:    [Metrics] 🌐[URL]`

```text
🔴026💚040/050🔴034% 👷03 ✅DONE
   ⚡01.8↑/03.3 🚀04.2/s 📊09/17 ❌1 💾573MB ⏱️05:42 🌐ijoker88au.com
🟢078🟡041/050🟡073% 👷09 ⛔E503
   ⚡05.5↑/04.7 🚀02.8/s 📊57/21 ❌1 💾905MB ⏱️02:05 🌐google.com
🟡009🟡016/050🔴011% 👷02 ⛔E404
   ⚡08.0↑/04.0 🚀02.2/s 📊01/08 ❌3 💾108MB ⏱️00:55 🌐example.org
🟢132🟡007/050🔴009% 👷03 ✅DONE
   ⚡05.3↑/04.0 🚀08.4/s 📊13/119 ❌1 💾538MB ⏱️02:45 🌐api.service.net
🟢117💚005/050💚097% 👷03 ✅DONE
   ⚡06.5↑/03.0 🚀07.2/s 📊114/03 ❌4 💾103MB ⏱️00:04 🌐very-long-domain-name-test.co.uk
```

## 8. Compact Blocks
**Legend:**
`Line 1: [ProxyH][Count][HistH][Bonus]/[Total][RunH][Run%] [Block 1]
Line 2:    [Block 2] [Block 3] 🌐[URL]`

```text
🔴026💚040/050🔴034% [✅DONE][⏱️05:42]
   [💾573MB][⚡01.8][🚀04.2/s][📊09/17][❌1] 🌐ijoker88au.com
🟢078🟡041/050🟡073% [⛔E503][⏱️02:05]
   [💾905MB][⚡05.5][🚀02.8/s][📊57/21][❌1] 🌐google.com
🟡009🟡016/050🔴011% [⛔E404][⏱️00:55]
   [💾108MB][⚡08.0][🚀02.2/s][📊01/08][❌3] 🌐example.org
🟢132🟡007/050🔴009% [✅DONE][⏱️02:45]
   [💾538MB][⚡05.3][🚀08.4/s][📊13/119][❌1] 🌐api.service.net
🟢117💚005/050💚097% [✅DONE][⏱️00:04]
   [💾103MB][⚡06.5][🚀07.2/s][📊114/03][❌4] 🌐very-long-domain-name-test.co.uk
```

## 9. Visual Separators
**Legend:**
`Line 1: [ProxyH][Count][HistH][Bonus]/[Total][RunH][Run%] | [Status] | [Time]
Line 2:    | [Sys] | [Net] | [Stats] 🌐[URL]`

```text
🔴026💚040/050🔴034% | ✅DONE | ⏱️05:42/26m
   | 💾573MB 🖥️48% | ⚡01.8 🚀04.2/s | 📊09/17 ❌1 🌐ijoker88au.com
🟢078🟡041/050🟡073% | ⛔E503 | ⏱️02:05/84m
   | 💾905MB 🖥️06% | ⚡05.5 🚀02.8/s | 📊57/21 ❌1 🌐google.com
🟡009🟡016/050🔴011% | ⛔E404 | ⏱️00:55/26m
   | 💾108MB 🖥️88% | ⚡08.0 🚀02.2/s | 📊01/08 ❌3 🌐example.org
🟢132🟡007/050🔴009% | ✅DONE | ⏱️02:45/94m
   | 💾538MB 🖥️42% | ⚡05.3 🚀08.4/s | 📊13/119 ❌1 🌐api.service.net
🟢117💚005/050💚097% | ✅DONE | ⏱️00:04/88m
   | 💾103MB 🖥️60% | ⚡06.5 🚀07.2/s | 📊114/03 ❌4 🌐very-long-domain-name-test.co.uk
```

## 10. Arrow Flow
**Legend:**
`Line 1: [ProxyH][Count][HistH][Bonus]/[Total][RunH][Run%] -> [Status]
Line 2:    -> [Metrics] -> 🌐[URL]`

```text
🔴026💚040/050🔴034% -> ✅DONE
   -> ⏱️05:42 💾573MB ⚡01.8 📊09/17 ❌1 -> 🌐ijoker88au.com
🟢078🟡041/050🟡073% -> ⛔E503
   -> ⏱️02:05 💾905MB ⚡05.5 📊57/21 ❌1 -> 🌐google.com
🟡009🟡016/050🔴011% -> ⛔E404
   -> ⏱️00:55 💾108MB ⚡08.0 📊01/08 ❌3 -> 🌐example.org
🟢132🟡007/050🔴009% -> ✅DONE
   -> ⏱️02:45 💾538MB ⚡05.3 📊13/119 ❌1 -> 🌐api.service.net
🟢117💚005/050💚097% -> ✅DONE
   -> ⏱️00:04 💾103MB ⚡06.5 📊114/03 ❌4 -> 🌐very-long-domain-name-test.co.uk
```

## 11. Data Dense
**Legend:**
`Line 1: [ProxyH][Count][HistH][Bonus]/[Total][RunH][Run%] 📦[Sys] ⚡[Net]
Line 2:    📊[Stats] ⏱️[Time] 🌐[URL]`

```text
🔴026💚040/050🔴034% 💾573MB 🖥️48% ⚡01.8 🚀04.2/s
   📊09/17 ❌1 ✅DONE ⏱️05:42/26m 👷03 🌐ijoker88au.com
🟢078🟡041/050🟡073% 💾905MB 🖥️06% ⚡05.5 🚀02.8/s
   📊57/21 ❌1 ⛔E503 ⏱️02:05/84m 👷09 🌐google.com
🟡009🟡016/050🔴011% 💾108MB 🖥️88% ⚡08.0 🚀02.2/s
   📊01/08 ❌3 ⛔E404 ⏱️00:55/26m 👷02 🌐example.org
🟢132🟡007/050🔴009% 💾538MB 🖥️42% ⚡05.3 🚀08.4/s
   📊13/119 ❌1 ✅DONE ⏱️02:45/94m 👷03 🌐api.service.net
🟢117💚005/050💚097% 💾103MB 🖥️60% ⚡06.5 🚀07.2/s
   📊114/03 ❌4 ✅DONE ⏱️00:04/88m 👷03 🌐very-long-domain-name-test.co.uk
```

## 12. Audit Heavy
**Legend:**
`Line 1: [ProxyH][Count][HistH][Bonus]/[Total][RunH][Run%] ❌[Err] 📊[Stats]
Line 2:    [Sys] [Net] [Time] 🌐[URL]`

```text
🔴026💚040/050🔴034% ❌1 📊09/17
   💾573MB 🖥️48% ⚡01.8↑/03.3 🚀04.2/s ✅DONE ⏱️05:42 🌐ijoker88au.com
🟢078🟡041/050🟡073% ❌1 📊57/21
   💾905MB 🖥️06% ⚡05.5↑/04.7 🚀02.8/s ⛔E503 ⏱️02:05 🌐google.com
🟡009🟡016/050🔴011% ❌3 📊01/08
   💾108MB 🖥️88% ⚡08.0↑/04.0 🚀02.2/s ⛔E404 ⏱️00:55 🌐example.org
🟢132🟡007/050🔴009% ❌1 📊13/119
   💾538MB 🖥️42% ⚡05.3↑/04.0 🚀08.4/s ✅DONE ⏱️02:45 🌐api.service.net
🟢117💚005/050💚097% ❌4 📊114/03
   💾103MB 🖥️60% ⚡06.5↑/03.0 🚀07.2/s ✅DONE ⏱️00:04 🌐very-long-domain-name-test.co.uk
```

## 13. Speed Reader
**Legend:**
`Line 1: [ProxyH][Count][HistH][Bonus]/[Total][RunH][Run%] 🚀[Thru] ⚡[Lat]
Line 2:    [Rest] 🌐[URL]`

```text
🔴026💚040/050🔴034% 🚀04.2/s ⚡01.8↑/03.3
   ⏱️05:42 💾573MB 📊09/17 ❌1 ✅DONE 👷03 🌐ijoker88au.com
🟢078🟡041/050🟡073% 🚀02.8/s ⚡05.5↑/04.7
   ⏱️02:05 💾905MB 📊57/21 ❌1 ⛔E503 👷09 🌐google.com
🟡009🟡016/050🔴011% 🚀02.2/s ⚡08.0↑/04.0
   ⏱️00:55 💾108MB 📊01/08 ❌3 ⛔E404 👷02 🌐example.org
🟢132🟡007/050🔴009% 🚀08.4/s ⚡05.3↑/04.0
   ⏱️02:45 💾538MB 📊13/119 ❌1 ✅DONE 👷03 🌐api.service.net
🟢117💚005/050💚097% 🚀07.2/s ⚡06.5↑/03.0
   ⏱️00:04 💾103MB 📊114/03 ❌4 ✅DONE 👷03 🌐very-long-domain-name-test.co.uk
```

## 14. Status Anchored
**Legend:**
`Line 1: [ProxyH][Count][HistH][Bonus]/[Total][RunH][Run%] ⚓[Status]
Line 2:    [Metrics] 🌐[URL]`

```text
🔴026💚040/050🔴034% ✅ DONE
   📊09/17 ❌1 💾573MB 🖥️48% ⚡01.8 🚀04.2/s ⏱️05:42 👷03 🌐ijoker88au.com
🟢078🟡041/050🟡073% ⛔ E503
   📊57/21 ❌1 💾905MB 🖥️06% ⚡05.5 🚀02.8/s ⏱️02:05 👷09 🌐google.com
🟡009🟡016/050🔴011% ⛔ E404
   📊01/08 ❌3 💾108MB 🖥️88% ⚡08.0 🚀02.2/s ⏱️00:55 👷02 🌐example.org
🟢132🟡007/050🔴009% ✅ DONE
   📊13/119 ❌1 💾538MB 🖥️42% ⚡05.3 🚀08.4/s ⏱️02:45 👷03 🌐api.service.net
🟢117💚005/050💚097% ✅ DONE
   📊114/03 ❌4 💾103MB 🖥️60% ⚡06.5 🚀07.2/s ⏱️00:04 👷03 🌐very-long-domain-name-test.co.uk
```

## 15. The Complete Stack
**Legend:**
`Line 1: [ProxyH][Count][HistH][Bonus]/[Total][RunH][Run%] [All Icons]
Line 2:    [All Values] 🌐[URL]`

```text
🔴026💚040/050🔴034% ✅ 💾 🖥️ ❌ ⚡ 🚀 📊 ⏱️
   DONE 573MB 48% 1 01.8 04.2/s 09/17 05:42 🌐ijoker88au.com
🟢078🟡041/050🟡073% ⛔ 💾 🖥️ ❌ ⚡ 🚀 📊 ⏱️
   E503 905MB 06% 1 05.5 02.8/s 57/21 02:05 🌐google.com
🟡009🟡016/050🔴011% ⛔ 💾 🖥️ ❌ ⚡ 🚀 📊 ⏱️
   E404 108MB 88% 3 08.0 02.2/s 01/08 00:55 🌐example.org
🟢132🟡007/050🔴009% ✅ 💾 🖥️ ❌ ⚡ 🚀 📊 ⏱️
   DONE 538MB 42% 1 05.3 08.4/s 13/119 02:45 🌐api.service.net
🟢117💚005/050💚097% ✅ 💾 🖥️ ❌ ⚡ 🚀 📊 ⏱️
   DONE 103MB 60% 4 06.5 07.2/s 114/03 00:04 🌐very-long-domain-name-test.co.uk
```
