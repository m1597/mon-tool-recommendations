# MON Recommended Browser Extensions

[简体中文](BROWSER-EXTENSIONS.md) | [English](BROWSER-EXTENSIONS.en.md)

[Download the illustrated PDF](output/pdf/MON-Browser-Extension-Recommendations.pdf)

> Images come from the corresponding official website, extension store, or GitHub page and are included only to illustrate the interface and product.

This list collects useful extensions for Chrome, Edge, and other Chromium-based browsers. Every entry includes an overview, key features, advantages, and an installation link; open-source projects also include their GitHub repository.

> Selection principle: the author recommends only broadly useful software, browser extensions, Android apps, and websites that suit many users. Highly specialized tools and websites serving narrow scenarios are outside this list.

> Before installing, verify the publisher, permissions, and privacy notice, and prefer the official store or project repository. Download video only when you created it, have permission, or the platform allows it. Follow platform terms, copyright rules, and local law; do not use these tools to bypass membership, payment, or regional restrictions.

### AdGuard AdBlocker

![AdGuard AdBlocker interface](assets/extensions/adguard.png)

AdGuard AdBlocker is a cross-browser content-filtering extension that reduces ads, trackers, and malicious-page distractions.

- **Features:** Blocks banners, pop-ups, and video ads; reduces tracking; adds phishing protection, element blocking, a filtering log, and custom rules.
- **Advantages:** Useful defaults work immediately; it can be paused per site; filtering and privacy controls are extensive; Chrome, Edge, Firefox, and other browsers are supported.
- **Install:** [Chrome Web Store](https://chromewebstore.google.com/detail/adguard-adblocker/bgnkhhnnamicmpeenaelnjfhikgbkllg) · [Official website](https://adguard.com/en/adguard-browser-extension/overview.html)
- **GitHub:** [AdguardTeam/AdguardBrowserExtension](https://github.com/AdguardTeam/AdguardBrowserExtension)

### Tampermonkey

![Tampermonkey interface](assets/extensions/tampermonkey.png)

Tampermonkey is a userscript manager that lets the browser install and run custom scripts for particular websites.

- **Features:** Installs, edits, enables, disables, and updates userscripts; matches scripts to URLs; manages permissions, storage, backups, and synchronization.
- **Advantages:** A large userscript ecosystem; centralized script management; a capable editor and updater; useful for adding personal improvements to frequently used sites.
- **Install:** [Official website and browser links](https://www.tampermonkey.net/)

### Lime Start Page

![Lime Start Page interface](assets/extensions/lime-start.png)

Lime Start Page is a clean new-tab extension that combines search, shortcuts, and background customization on one page.

- **Features:** Multiple search engines, website shortcuts and folders, notes, static or animated wallpapers, Bing daily images, and dark mode.
- **Advantages:** A clean page without a noisy news feed; plentiful customization; clear access to frequent sites; a pleasant replacement for the default new-tab page.
- **Install:** [Chrome Web Store](https://chromewebstore.google.com/detail/aajmeahnoefldipnjgodkobfdcpmapno) · [Official website](https://limestart.cn/)

### PhotoShow

![PhotoShow interface](assets/extensions/photoshow.png)

PhotoShow displays a high-resolution preview when the pointer hovers over a thumbnail, avoiding repeated trips to image detail pages.

- **Features:** Hover to enlarge images; save, copy, or open them in a new tab; rotate or flip previews; supports many popular websites.
- **Advantages:** Fewer clicks and back-navigation; quick previews; convenient keyboard shortcuts; broad website coverage.
- **Install:** [Chrome Web Store](https://chromewebstore.google.com/detail/photoshow/mgpdnhlllbpncjpgokgfogidhoegebod)
- **GitHub:** [Mr-VincentW/PhotoShow](https://github.com/Mr-VincentW/PhotoShow) (historical source repository; the store build is still maintained after its Manifest V3 migration, but this repository is no longer kept in sync)

### Extension Manager

![Extension Manager interface](assets/extensions/extension-manager.png)

Extension Manager provides one compact panel for controlling installed browser extensions, especially useful when many are installed.

- **Features:** Search, enable, and disable extensions; create groups and batch actions; automate toggles by URL, browser profile, operating system, or time; import and export extension lists.
- **Advantages:** Avoids repeated visits to the browser's extension page; automation rules fit work and entertainment contexts; easy migration; open source and does not collect user data.
- **Install:** [Chrome Web Store](https://chromewebstore.google.com/detail/extension-manager/efajbgpnlnobnkgdcgcnclngeolnmggp) · [Official documentation](https://ext.jgrass.cc/)
- **GitHub:** [JasonGrass/auto-extension-manager](https://github.com/JasonGrass/auto-extension-manager)

### NeatDownloadManager Extension

![NeatDownloadManager Extension interface](assets/extensions/neat-download-manager-extension.png)

NeatDownloadManager Extension connects the browser to the Neat Download Manager desktop application and hands web downloads to it.

- **Features:** Captures browser download links, sends jobs to Neat Download Manager, and helps identify audio and video resources on web pages.
- **Advantages:** Works naturally with the desktop app's multithreading, resume, and queue features; simple browser workflow; ideal for existing Neat Download Manager users.
- **Install:** [Chrome Web Store](https://chromewebstore.google.com/detail/neatdownloadmanager-exten/cpcifbdmkopohnnofedkjghjiclmhdah) · [Desktop app website](https://neatdownloadmanager.com/)

> The Neat Download Manager desktop application must be installed and running; the extension is not a standalone downloader.

### IDM Integration Module

![IDM Integration Module interface](assets/extensions/idm-integration-module.png)

IDM Integration Module is Internet Download Manager's official browser extension for handing browser downloads to IDM.

- **Features:** Automatically captures file downloads, calls IDM queues, and displays a download panel on supported web media.
- **Advantages:** Stable integration with the IDM desktop app; uses IDM's segmented downloads, resume, and scheduling; requires little attention in daily use.
- **Install:** [Chrome Web Store](https://chromewebstore.google.com/detail/idm-integration-module/ngpampappnmepgilojfohadhhmbhlaek) · [Official setup guide](https://www.internetdownloadmanager.com/register/new_faq/chrome_extension.html)

> Install Internet Download Manager first. Follow IDM's official setup page to the store so that you do not install an imitation extension.

> Bilibili selection guide: choose Bilibili Evolved for broad player and page customization; try bilibili Pro for episode ranges and download queues; consider Download Video Helper for a lighter open-source option that also supports Douyin. None of these tools grants access to content you were not already authorized to view.

### Bilibili Evolved

![Bilibili Evolved project page](assets/extensions/bilibili-evolved.png)

Bilibili Evolved is a modular Bilibili enhancement userscript whose download features are only one part of a broader toolkit. It requires a userscript manager such as Tampermonkey.

- **Features:** Customizes the player and page layout; downloads video, audio, covers, or subtitles; adds shortcuts, dark mode, feed, and comment enhancements.
- **Advantages:** Broad scope; components can be enabled as needed; flexible configuration; open source with substantial documentation and community resources.
- **Install:** [Project documentation](https://bilibili-evolved-doc.vercel.app/)
- **GitHub:** [the1812/Bilibili-Evolved](https://github.com/the1812/Bilibili-Evolved)

### bilibili Pro

![bilibili Pro project page](assets/extensions/bilibili-pro.png)

bilibili Pro is an open-source Manifest V3 browser extension focused on downloads and playback assistance on Bilibili video pages.

- **Features:** Downloads the current episode, all episodes, or a selected range; manages a queue with pause, resume, and cancel; adds frame stepping, GIF creation, and screenshots.
- **Advantages:** Fine-grained episode selection; clear task states; local media processing; explicitly does not bypass paid, membership, or regional access restrictions.
- **Install:** [GitHub project and setup guide](https://github.com/dt12e0/bilibili-Pro)
- **GitHub:** [dt12e0/bilibili-Pro](https://github.com/dt12e0/bilibili-Pro)

### Download Video Helper

![Download Video Helper project page](assets/extensions/download-video-helper.png)

Download Video Helper is an open-source Manifest V3 extension for everyday video saving and link-copying on Bilibili and Douyin.

- **Features:** Detects and downloads video resources, locally combines Bilibili DASH audio and video streams, and helps copy or share video links.
- **Advantages:** Public source code; local processing without uploading video to a third-party server; covers both Bilibili and Douyin; clear installation instructions.
- **Install:** [GitHub project and setup guide](https://github.com/GGBond-8080/copyvideo)
- **GitHub:** [GGBond-8080/copyvideo](https://github.com/GGBond-8080/copyvideo)

## About This List

- Features, permissions, prices, and browser compatibility may change; consult the official pages for current details.
- Extensions expand the browser's permission surface, so review installed extensions regularly and remove those you no longer use.
- Issues and pull requests that add experience notes, correct links, or recommend another extension are welcome.