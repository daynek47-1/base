import http.client as h
E={101:("Server Offline","Host unreachable"),102:("DNS Error","Domain not resolved"),103:("Connection Error","Network issue"),104:("Timeout","Request timed out"),201:("ID/Name Not Found","Can't parse MERCHANTID"),202:("Captcha Detected","Bot protection"),301:("Unexpected Error","Unhandled exception"),302:("No Response","Empty response"),304:("Login Failed","Auth failed")}
E.update({c:(p,f"HTTP {c}")for c,p in h.responses.items()if c>=400})
G=lambda c:E.get(c,(f"Error {c}","Unknown"))
