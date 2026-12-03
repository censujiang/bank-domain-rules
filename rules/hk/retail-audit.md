# Hong Kong retail bank focused review — 2026-12-03

| Institution | Existing regional coverage | Findings and source |
| --- | --- | --- |
| HSBC HK | hsbc.com.hk | [Official mobile app](https://www.hsbc.com.hk/ways-to-bank/mobile-apps/banking/), [Reward+](https://www.hsbc.com.hk/credit-cards/rewards/app/); add exact production-oriented messaging/preferences hosts based on [community reference](https://github.com/specialmenfo/Surge/blob/master/Personal/Sgmodule/List/HongKongBank.list) and [passive DNS](https://robtex.com/en/dns-lookup/com/vv1865/cloud1/vam-hk/ap-east-1/int). Global HSBC, LivePerson, analytics and fingerprint vendors remain excluded. |
| CCB Asia | asia.ccb.com | [Official HK&MO app](https://www.asia.ccb.com/hongkong/personal/banking_channels/mobile_banking.html), [login](https://www.asia.ccb.com/logon/en/), [mobile support](https://mobile.asia.ccb.com/PersonalHKMBWeb/resources/hongkong/personal/global/security_tips.html); all already match. Separate hk.ccb.com represents CCB HK branch. Macau may share the Asia namespace. |
| NCB | ncb.com.hk | [Official app](https://www.ncb.com.hk/nanyang_bank/html/121112.html), [bank-branded information site](https://www.ncbinfo.com/en/content/openapi_notice_on_using_banking_services_via_third-party_website_app); add ncbinfo.com, corroborated by [community rule](https://github.com/LufsX/Ruleset/blob/4dbb201edfb95bba78f3963dc0fe6c5977f444e4/List/BankHK_NCB.conf). Additional host candidates are not promoted. |
| CNCBI | exact web and i-banking hosts | [inMotion support](https://www.cncbinternational.com/personal/e-banking/inmotion/en/support/index.html), [Open API portal](https://openapi.cncbinternational.com/?locale=zh_TW); add exact Open API host. Other branch services may share hosts; no blanket parent suffix. |
| BOCHK | bochk.com, boccc.com.hk | [Official certificate/domain guidance](https://www.bochk.com/en/security.common.html) identifies www, its, cib and igtb hosts; already matched. Older roots and market-data vendors not confirmed. |
| ZA Bank | bank.za.group plus exact asset hosts | [Official App terms](https://cdn.za.group/bank/app/info/en/static/1002872.html) support cdn.za.group. [Passive DNS](https://canon-hz.whisper.security/host/za.group/subdomains), [community list A](https://github.com/mrlangchen/Network-Rules/blob/795f28a6ccc6d0cd97c2d807691c70afe7253eca/rules/HKBank.list) and [community list B](https://github.com/StricklandF/Filter/blob/1d8f373689977ca493193c6c1d5ed9ba58b906b6/ZABHK.list) support exact bankappgw and appguard hosts provisionally. Group-wide suffix remains excluded. Investment domains remain in other. |
| EleBank | elebank.com, airstarbank.com | [Official rebrand](https://www.elebank.com/zh-cn/PR_20260423.html), [official app listing](https://play.google.com/store/apps/details?gl=HK&id=com.airstarbank.mobilebanking) still lists old support email. Keep both. No generic Xiaomi or Tencent cloud suffix. |
| WeLab Bank | welab.bank | [Bank security notice](https://www.welab.bank/en/newsroom/welab-bank-fraudulent-website-and-mobile-app-alert-30-july-2025/) distinguishes official bank and group websites. Group operates across regions, so no broad welab.co; generic Branch.io services are excluded. |

## New included entries

- `ncbinfo.com`
- `openapi.cncbinternational.com`
- `cdn.za.group`
- `bankappgw.za.group`
- `appguard.za.group`
- `eapi.preferences.prod.ap-east-1.vam-hk.cloud1.vv1865.com`
- `messaging.prod.ap-east-1.vam-hk.cloud1.vv1865.com`

Official-source entries and provisional community/passive-DNS entries are distinguished in the database. Public site evidence does not establish complete app endpoint coverage, current registrant ownership, or successful login/transaction routing. No authenticated traffic or active endpoint probing was performed. Further validation should use sanitized destination-only observations from authorized client traffic. No private user information is included.

HK main: 79; all merged: 138. The regional bundle is unchanged and continues referencing HK main.
