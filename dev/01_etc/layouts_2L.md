# Two-Line Console Layout Options

## 16. 2L Reference
**Legend:**
`Line 1: [ProxyH][Count][HistH][Bonus]/[Total][RunH][Run%][StatusIcon][StatusText]
Line 2: ↳ ⏱️[Elapsed] 📊[Success]/[Fail] ⚡[Latency] 👷[Worker] 🌐[URL]`

```text
🔴085💚050/050🔴005%✅DONE
   ↳ ⏱️03:42 📊05/80 ⚡01.0 👷05 🌐ijoker88au.com
🟢112💚001/050💚096%⛔E404
   ↳ ⏱️01:58 📊108/04 ⚡05.5 👷01 🌐google.com
🟢062💚023/050🔴029%✅DONE
   ↳ ⏱️03:59 📊18/44 ⚡05.2 👷06 🌐example.org
🟡028🟡002/050💚096%⛔E503
   ↳ ⏱️05:35 📊27/01 ⚡09.2 👷06 🌐api.service.net
🟡148💚029/050🟡061%⛔E404
   ↳ ⏱️05:36 📊91/57 ⚡03.1 👷06 🌐very-long-domain-name-test.co.uk
```

## 17. 2L Detailed
**Legend:**
`Line 1: [ProxyH][Count][HistH][Bonus]/[Total][RunH][Run%][StatusIcon][StatusText] ⏱️[Elapsed]/[Total]
Line 2:    💾[Mem] 🖥️[CPU] ❌[Err] ⚡[Latency]↑/[Avg] 🚀[Throughput] 🌐[URL]`

```text
🔴085💚050/050🔴005%✅DONE ⏱️03:42/96m
   💾467MB 🖥️37% ❌8 ⚡01.0↑/04.5 🚀00.6/s 🌐ijoker88au.com
🟢112💚001/050💚096%⛔E404 ⏱️01:58/85m
   💾994MB 🖥️76% ❌6 ⚡05.5↑/03.3 🚀01.7/s 🌐google.com
🟢062💚023/050🔴029%✅DONE ⏱️03:59/34m
   💾185MB 🖥️42% ❌8 ⚡05.2↑/03.5 🚀06.2/s 🌐example.org
🟡028🟡002/050💚096%⛔E503 ⏱️05:35/95m
   💾522MB 🖥️11% ❌9 ⚡09.2↑/03.8 🚀07.7/s 🌐api.service.net
🟡148💚029/050🟡061%⛔E404 ⏱️05:36/65m
   💾668MB 🖥️87% ❌3 ⚡03.1↑/03.2 🚀07.9/s 🌐very-long-domain-name-test.co.uk
```

## 18. 2L Network Stack
**Legend:**
`Line 1: [ProxyH][Count][HistH][Bonus]/[Total][RunH][Run%] ⚡[Latency]ms 👷[Worker]
Line 2:    [StatusIcon][StatusText] 📊[Success]/[Fail] 🚀[Throughput] 🌐[URL]`

```text
🔴085💚050/050🔴005% ⚡01.0ms 👷05
   ✅DONE 📊05/80 🚀00.6/s 🌐ijoker88au.com
🟢112💚001/050💚096% ⚡05.5ms 👷01
   ⛔E404 📊108/04 🚀01.7/s 🌐google.com
🟢062💚023/050🔴029% ⚡05.2ms 👷06
   ✅DONE 📊18/44 🚀06.2/s 🌐example.org
🟡028🟡002/050💚096% ⚡09.2ms 👷06
   ⛔E503 📊27/01 🚀07.7/s 🌐api.service.net
🟡148💚029/050🟡061% ⚡03.1ms 👷06
   ⛔E404 📊91/57 🚀07.9/s 🌐very-long-domain-name-test.co.uk
```

## 19. 2L Audit Stack
**Legend:**
`Line 1: [ProxyH][Count][HistH][Bonus]/[Total][RunH][Run%] ❌[Errors] ⛔[FailCount]
Line 2:    [StatusIcon][StatusText] ⏱️[Elapsed] 📊[Success] 🌐[URL]`

```text
🔴085💚050/050🔴005% ❌8 ⛔80
   ✅DONE ⏱️03:42 📊05 🌐ijoker88au.com
🟢112💚001/050💚096% ❌6 ⛔04
   ⛔E404 ⏱️01:58 📊108 🌐google.com
🟢062💚023/050🔴029% ❌8 ⛔44
   ✅DONE ⏱️03:59 📊18 🌐example.org
🟡028🟡002/050💚096% ❌9 ⛔01
   ⛔E503 ⏱️05:35 📊27 🌐api.service.net
🟡148💚029/050🟡061% ❌3 ⛔57
   ⛔E404 ⏱️05:36 📊91 🌐very-long-domain-name-test.co.uk
```

## 20. 2L Clean Split
**Legend:**
`Line 1: [ProxyH][Count][HistH][Bonus]/[Total][RunH][Run%]
Line 2:    [StatusIcon] ⏱️[Elapsed] 📊[Stats] ⚡[Latency] 🌐[URL]`

```text
🔴085💚050/050🔴005%
   ✅ ⏱️03:42 📊05/80 ⚡01.0 🌐ijoker88au.com
🟢112💚001/050💚096%
   ⛔ ⏱️01:58 📊108/04 ⚡05.5 🌐google.com
🟢062💚023/050🔴029%
   ✅ ⏱️03:59 📊18/44 ⚡05.2 🌐example.org
🟡028🟡002/050💚096%
   ⛔ ⏱️05:35 📊27/01 ⚡09.2 🌐api.service.net
🟡148💚029/050🟡061%
   ⛔ ⏱️05:36 📊91/57 ⚡03.1 🌐very-long-domain-name-test.co.uk
```
