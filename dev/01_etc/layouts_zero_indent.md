# Zero-Indent Columnar Layouts

## 1. Block Match
**Legend:**
`Row 1: [Prefix]          [Status]  [Time]
Row 2: [Sys+Work+Err]    [Stats]   [Net]     [URL]`

```text
🟢057💚046/050💚082%  ✅DONE   ⏱️02:00/40m
💾229MB 🖥️83% 👷07 ❌7   📊47/10   ⚡06.8↑/03.4   🌐ijoker88au.com
🟡061🟡030/050🔴049%  ⛔E503   ⏱️05:43/79m
💾423MB 🖥️54% 👷05 ❌3   📊30/31   ⚡09.1↑/02.0   🌐google.com
🟡006🟡021/050🔴000%  ⛔E503   ⏱️03:21/24m
💾554MB 🖥️81% 👷03 ❌1   📊00/06   ⚡07.1↑/03.2   🌐example.org
🟡031💚001/050🟡051%  ⛔E503   ⏱️00:40/49m
💾407MB 🖥️52% 👷07 ❌0   📊16/15   ⚡02.6↑/04.0   🌐api.service.net
🟡094🟡008/050💚095%  ✅DONE   ⏱️04:11/57m
💾210MB 🖥️74% 👷09 ❌4   📊90/04   ⚡06.3↑/02.4   🌐very-long-domain-name-test.co.uk
```

## 2. Align Left
**Legend:**
`Row 1: [Prefix]          ✅[Status] ⏱️[Time]
Row 2: 💾[Sys] 📊[Stats]    ⚡[Net]    🚀[Thru]   🌐[URL]`

```text
🟢057💚046/050💚082%  ✅DONE      ⏱️02:00/40m
💾229MB 📊47/10        ⚡06.8      🚀09.7/s       🌐ijoker88au.com
🟡061🟡030/050🔴049%  ⛔E503      ⏱️05:43/79m
💾423MB 📊30/31        ⚡09.1      🚀03.1/s       🌐google.com
🟡006🟡021/050🔴000%  ⛔E503      ⏱️03:21/24m
💾554MB 📊00/06        ⚡07.1      🚀04.5/s       🌐example.org
🟡031💚001/050🟡051%  ⛔E503      ⏱️00:40/49m
💾407MB 📊16/15        ⚡02.6      🚀07.1/s       🌐api.service.net
🟡094🟡008/050💚095%  ✅DONE      ⏱️04:11/57m
💾210MB 📊90/04        ⚡06.3      🚀08.8/s       🌐very-long-domain-name-test.co.uk
```

## 3. The Stack
**Legend:**
`Row 1: [Prefix]          ✅[Status] 🌐[URL]
Row 2: 💾[Sys] 👷[Work]     📊[Stats]  ⏱️[Time]`

```text
🟢057💚046/050💚082%  ✅DONE      🌐ijoker88au.com
💾229MB 👷07 ❌7        📊47/10      ⏱️02:00/40m
🟡061🟡030/050🔴049%  ⛔E503      🌐google.com
💾423MB 👷05 ❌3        📊30/31      ⏱️05:43/79m
🟡006🟡021/050🔴000%  ⛔E503      🌐example.org
💾554MB 👷03 ❌1        📊00/06      ⏱️03:21/24m
🟡031💚001/050🟡051%  ⛔E503      🌐api.service.net
💾407MB 👷07 ❌0        📊16/15      ⏱️00:40/49m
🟡094🟡008/050💚095%  ✅DONE      🌐very-long-domain-name-test.co.uk
💾210MB 👷09 ❌4        📊90/04      ⏱️04:11/57m
```

## 4. Compact Columns
**Legend:**
`Row 1: [Prefix]          ✅[Status] ⚡[Lat]
Row 2: 📊[Stats] ❌[Err]     ⏱️[Time]   🚀[Thru]   🌐[URL]`

```text
🟢057💚046/050💚082%  ✅DONE      ⚡06.8↑/03.4
📊47/10 ❌7          ⏱️02:00/40m    🚀09.7/s       🌐ijoker88au.com
🟡061🟡030/050🔴049%  ⛔E503      ⚡09.1↑/02.0
📊30/31 ❌3          ⏱️05:43/79m    🚀03.1/s       🌐google.com
🟡006🟡021/050🔴000%  ⛔E503      ⚡07.1↑/03.2
📊00/06 ❌1          ⏱️03:21/24m    🚀04.5/s       🌐example.org
🟡031💚001/050🟡051%  ⛔E503      ⚡02.6↑/04.0
📊16/15 ❌0          ⏱️00:40/49m    🚀07.1/s       🌐api.service.net
🟡094🟡008/050💚095%  ✅DONE      ⚡06.3↑/02.4
📊90/04 ❌4          ⏱️04:11/57m    🚀08.8/s       🌐very-long-domain-name-test.co.uk
```

## 5. Full Justified
**Legend:**
`Attempting to justify blocks strictly.`

```text
🟢057💚046/050💚082%  ✅DONE   ⏱️02:00      ⚡06.8
💾229MB 🖥️83% 👷07       📊47/10   ❌7        🌐ijoker88au.com
🟡061🟡030/050🔴049%  ⛔E503   ⏱️05:43      ⚡09.1
💾423MB 🖥️54% 👷05       📊30/31   ❌3        🌐google.com
🟡006🟡021/050🔴000%  ⛔E503   ⏱️03:21      ⚡07.1
💾554MB 🖥️81% 👷03       📊00/06   ❌1        🌐example.org
🟡031💚001/050🟡051%  ⛔E503   ⏱️00:40      ⚡02.6
💾407MB 🖥️52% 👷07       📊16/15   ❌0        🌐api.service.net
🟡094🟡008/050💚095%  ✅DONE   ⏱️04:11      ⚡06.3
💾210MB 🖥️74% 👷09       📊90/04   ❌4        🌐very-long-domain-name-test.co.uk
```
