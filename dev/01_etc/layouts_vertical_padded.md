# Vertical Grid Layouts (Single Prefix)

## 1. Grid Aligned (Padded)
**Legend:**
`Line 1: [Prefix] [Status]       [Time]         [Latency]
Line 2: [Empty ] [System]       [Stats]        [Throughput] [URL]`

```text
🟡020💚038/050🔴020% ⛔E503 ⏱️05:47/36m ⚡06.6↑/03.9
                  💾380MB 📊04/16 🚀00.8/s       🌐ijoker88au.com
🟡142🟡037/050🔴007% ✅DONE ⏱️02:27/54m ⚡04.5↑/03.4
                  💾692MB 📊11/131 🚀04.1/s       🌐google.com
🔴046💚015/050🔴021% ✅DONE ⏱️04:52/44m ⚡02.4↑/04.7
                  💾499MB 📊10/36 🚀09.6/s       🌐example.org
🟡021🟡014/050💚095% ✅DONE ⏱️04:50/46m ⚡09.0↑/02.0
                  💾237MB 📊20/01 🚀01.0/s       🌐api.service.net
🟡129💚019/050🟡067% ⛔E404 ⏱️05:31/69m ⚡00.7↑/03.8
                  💾804MB 📊87/42 🚀03.8/s       🌐very-long-domain-name-test.co.uk
```

## 2. Emoji Columnar (Padded)
**Legend:**
`Line 1: [Prefix] ✅[Status] ⏱️[Time] ⚡[Lat]
Line 2: [Empty ] 💾[Sys]    📊[Stats]🚀[Thru] 🌐[URL]`

```text
🟡020💚038/050🔴020% ⛔E503 ⏱️05:47/36m ⚡06.6↑/03.9
                  💾380MB    📊04/16 🚀00.8/s       🌐ijoker88au.com
🟡142🟡037/050🔴007% ✅DONE ⏱️02:27/54m ⚡04.5↑/03.4
                  💾692MB    📊11/131 🚀04.1/s       🌐google.com
🔴046💚015/050🔴021% ✅DONE ⏱️04:52/44m ⚡02.4↑/04.7
                  💾499MB    📊10/36 🚀09.6/s       🌐example.org
🟡021🟡014/050💚095% ✅DONE ⏱️04:50/46m ⚡09.0↑/02.0
                  💾237MB    📊20/01 🚀01.0/s       🌐api.service.net
🟡129💚019/050🟡067% ⛔E404 ⏱️05:31/69m ⚡00.7↑/03.8
                  💾804MB    📊87/42 🚀03.8/s       🌐very-long-domain-name-test.co.uk
```

## 3. Strict Vertical (Padded)
**Legend:**
`Line 1: [Prefix] [Status] [Time] [Lat] [Worker]
Line 2: [Empty ] [Sys]    [Stats][Thru][Err]    [URL]`

```text
🟡020💚038/050🔴020% ⛔E503 ⏱️05:47/36m ⚡06.6 👷07
                  💾380MB    📊04/16 🚀00.8/s ❌9 🌐ijoker88au.com
🟡142🟡037/050🔴007% ✅DONE ⏱️02:27/54m ⚡04.5 👷06
                  💾692MB    📊11/131 🚀04.1/s ❌6 🌐google.com
🔴046💚015/050🔴021% ✅DONE ⏱️04:52/44m ⚡02.4 👷02
                  💾499MB    📊10/36 🚀09.6/s ❌6 🌐example.org
🟡021🟡014/050💚095% ✅DONE ⏱️04:50/46m ⚡09.0 👷01
                  💾237MB    📊20/01 🚀01.0/s ❌9 🌐api.service.net
🟡129💚019/050🟡067% ⛔E404 ⏱️05:31/69m ⚡00.7 👷06
                  💾804MB    📊87/42 🚀03.8/s ❌2 🌐very-long-domain-name-test.co.uk
```

## 4. Split Metrics (Padded)
**Legend:**
`Line 1: [Prefix] [Status] ⏱️[Time] ⚡[Lat]
Line 2: [Empty ] ❌[Err]    📊[Stats]🚀[Thru] 🌐[URL]`

```text
🟡020💚038/050🔴020% ⛔E503 ⏱️05:47/36m ⚡06.6↑/03.9
                  ❌9       📊04/16 🚀00.8/s       🌐ijoker88au.com
🟡142🟡037/050🔴007% ✅DONE ⏱️02:27/54m ⚡04.5↑/03.4
                  ❌6       📊11/131 🚀04.1/s       🌐google.com
🔴046💚015/050🔴021% ✅DONE ⏱️04:52/44m ⚡02.4↑/04.7
                  ❌6       📊10/36 🚀09.6/s       🌐example.org
🟡021🟡014/050💚095% ✅DONE ⏱️04:50/46m ⚡09.0↑/02.0
                  ❌9       📊20/01 🚀01.0/s       🌐api.service.net
🟡129💚019/050🟡067% ⛔E404 ⏱️05:31/69m ⚡00.7↑/03.8
                  ❌2       📊87/42 🚀03.8/s       🌐very-long-domain-name-test.co.uk
```

## 5. The 'Matrix' (Padded)
**Legend:**
`Line 1: [Prefix] 💾[Mem] ⏱️[Time] ⚡[Lat]
Line 2: [Empty ] 🖥️[CPU] 📊[Stats] 🚀[Thru] 🌐[URL]`

```text
🟡020💚038/050🔴020% 💾380MB ⏱️05:47/36m ⚡06.6↑/03.9
                  🖥️03%    📊04/16 🚀00.8/s       🌐ijoker88au.com
🟡142🟡037/050🔴007% 💾692MB ⏱️02:27/54m ⚡04.5↑/03.4
                  🖥️72%    📊11/131 🚀04.1/s       🌐google.com
🔴046💚015/050🔴021% 💾499MB ⏱️04:52/44m ⚡02.4↑/04.7
                  🖥️04%    📊10/36 🚀09.6/s       🌐example.org
🟡021🟡014/050💚095% 💾237MB ⏱️04:50/46m ⚡09.0↑/02.0
                  🖥️61%    📊20/01 🚀01.0/s       🌐api.service.net
🟡129💚019/050🟡067% 💾804MB ⏱️05:31/69m ⚡00.7↑/03.8
                  🖥️72%    📊87/42 🚀03.8/s       🌐very-long-domain-name-test.co.uk
```
