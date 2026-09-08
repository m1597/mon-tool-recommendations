# MON Recommended Android Apps

[简体中文](ANDROID-APPS.md) | [English](ANDROID-APPS.en.md)

[Download the complete illustrated PDF](output/pdf/MON-Tool-Recommendations.pdf)

> Images come from the corresponding official website, app store, or GitHub repository and are included only to illustrate the interface and product.

This list contains eight Android apps I use or recommend. Some also offer Windows, macOS, iOS, or Linux versions, and every entry explicitly lists its supported platforms.

> Selection principle: the author recommends only broadly useful software, browser extensions, Android apps, and websites that suit many users. Highly specialized tools and websites serving narrow scenarios are outside this list.

> Prefer official websites, app stores, or project repositories. File modification, Accessibility, ADB, Shizuku, root, and system-tuning features can affect data or device stability. Back up important data and understand the requested permissions before proceeding.

### LocalSend

![LocalSend Android interface](assets/android/localsend.png)

LocalSend is a free, open-source local-network transfer tool that sends files, folders, and text directly between devices without a cloud account.

- **Platforms:** Android, iOS/iPadOS, Windows, macOS, and Linux.
- **Features:** Discovers devices on the same LAN, sends files, folders, and text over encrypted HTTPS connections, and supports confirmation and PIN verification.
- **Advantages:** Excellent cross-platform coverage; no account, Internet connection, or third-party server required; no file recompression; simple interface.
- **Website/Download:** [localsend.org](https://localsend.org/)
- **GitHub:** [localsend/localsend](https://github.com/localsend/localsend)

### MT Manager

![MT Manager interface](assets/android/mt-manager.png)

MT Manager is a dual-pane Android file manager and APK analysis tool for power users, everyday file operations, development, and authorized reverse-engineering study.

- **Platforms:** Android.
- **Features:** Dual-pane file management, archive handling, text and hex editing, APK inspection and signing, Dex/Arsc/XML analysis, terminal access, network storage, and plugins.
- **Advantages:** Many tools in one app; efficient dual-pane copying and moving; deep archive and APK handling; complete and actively maintained documentation.
- **Website/Download:** [mt.cc](https://mt.cc/)

> Modify APKs, application resources, or third-party programs only when you own the files or have explicit permission, and follow software licenses and local law.

### Via Browser

![Via Browser interface](assets/android/via.png)

Via is a mobile browser focused on a small footprint, speed, and customization, suitable for users who dislike news feeds and feature bloat.

- **Platforms:** Android and iOS.
- **Features:** Multiple search engines, ad filtering, night mode, bookmark and settings sync, saved pages, translation, desktop mode, userscripts, and customizable home pages.
- **Advantages:** Tiny installation; quick startup and browsing; restrained interface; flexible home-page, toolbar, and per-site settings.
- **Website/Download:** [viayoo.com](https://www.viayoo.com/) · [Google Play](https://play.google.com/store/apps/details?id=mark.via.gp)

### LX Music

![LX Music interface](assets/android/lx-music.png)

LX Music is a free, open-source, cross-platform music player and discovery tool for playlists, local libraries, and custom music sources.

- **Platforms:** Android, Windows, macOS, and Linux.
- **Features:** Music search and playback, playlists and favorites, lyrics and desktop lyrics, custom sources, and self-hosted synchronization between desktop and mobile.
- **Advantages:** Free, open source, and ad-free; consistent desktop and Android experience; clean interface; extensive customization and synchronization options.
- **Website/Download:** [Official documentation and downloads](https://lxmusic.toside.cn/)
- **GitHub:** [Desktop](https://github.com/lyswhut/lx-music-desktop) · [Mobile](https://github.com/lyswhut/lx-music-mobile)

> The project itself does not grant music rights. Connect only lawful sources and play or download content only when authorized.

### Shizuku

![Shizuku interface](assets/android/shizuku.png)

Shizuku is an open-source Android permission bridge that lets compatible apps call selected system APIs through a service started with ADB or root.

- **Platforms:** Android.
- **Features:** Starts through wireless debugging, computer-assisted ADB, or root; centrally manages authorized apps; provides elevated system interfaces to compatible tools.
- **Advantages:** Many advanced tools can avoid reconnecting to a computer individually; authorization is easier to control than granting every app direct root access; open source with strong documentation.
- **Website/Download:** [shizuku.rikka.app](https://shizuku.rikka.app/)
- **GitHub:** [RikkaApps/Shizuku](https://github.com/RikkaApps/Shizuku)

> Shizuku does not automatically provide every root capability, and ADB permissions differ by device and Android version. Authorize only trusted apps and understand system-level actions before running them.

### GKD

![GKD icon](assets/android/gkd.png)

GKD is an open-source Android screen-action tool that combines Accessibility, selectors, and subscriptions to automate repetitive interactions on specific interfaces.

- **Platforms:** Android.
- **Features:** Matches nodes by application and screen, clicks controls when conditions are satisfied, imports local or remote rule subscriptions, and uses snapshot review to debug selectors.
- **Advantages:** Rules can be inspected, shared, enabled, or disabled individually; selectors are more precise than fixed coordinates; useful for repeated confirmations and predictable workflows.
- **Website/Download:** [gkd.li](https://gkd.li/)
- **GitHub:** [gkd-kit/gkd](https://github.com/gkd-kit/gkd)

> GKD does not include specific rules by default. Accessibility can read interfaces and perform taps, so use trusted subscriptions only and inspect their scope before enabling them.

### Qingzhuo

![Qingzhuo interface](assets/android/qingzhuo.png)

Qingzhuo is an Android storage-cleaning tool that uses rules to scan common caches, logs, and leftovers from uninstalled apps.

- **Platforms:** Android.
- **Features:** One-tap cleaning, general app cleanup, uninstall-remnant and APK cleanup, duplicate-file scanning, storage analysis, and photo organization.
- **Advantages:** Clear scan results; focused without being cumbersome; helps expose storage usage that ordinary file managers may miss.
- **Website/Download:** [Official Xiaomi App Store listing](https://app.mi.com/details?id=com.farplace.qingzhuo)

> Review every deletion list and keep backups of photos, chat attachments, and work files. “Detected” does not automatically mean “safe to delete.”

### Scene

![Scene interface](assets/android/scene.png)

Scene is an Android system-monitoring and performance-tuning toolbox for power users, with different capabilities depending on device permissions.

- **Platforms:** Android.
- **Features:** Monitors CPU, temperature, power, and frame rate; configures per-app scenes and performance policies; includes app, display, battery, and system utilities.
- **Advantages:** Consolidated monitoring; per-app policy switching; useful for diagnosing heat, battery drain, and frame drops; broad advanced controls.
- **Website/Download:** [Official Scene page](http://vtools.omarea.com/)
- **GitHub:** [helloklf/vtools](https://github.com/helloklf/vtools) (the public code mainly reflects older releases; consult current official release notes for present versions)

> ADB, Shizuku, and root modes expose different functions. Frequency, thermal, charging, and system changes can cause instability, overheating, battery drain, or data loss; keep defaults when you do not understand an option.

## About This List

- Platforms, features, prices, and licensing may change; consult official pages for current details.
- This list does not distribute modified, cracked, or unverified APK files.
- Issues and pull requests that add experience notes, correct links, or recommend another Android app are welcome.