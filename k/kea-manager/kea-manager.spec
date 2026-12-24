Name:          kea-manager
Version:       1.0
Release:       alt7.git9fa8422
License:       %gpl3only
Group:         System/Configuration/Other
Source:        %name-v%version.tar
BuildArch:     noarch

Summary:       Graphical management utility for KEA DHCP
Url:           https://github.com/x09/kea-manager

BuildRequires(pre): rpm-build-python3
BuildRequires(pre): rpm-build-licenses

Requires: python3-modules-tkinter
Requires: python3-module-matplotlib

%add_python3_path %_datadir/%name

%description
A graphical management utility for GNU/Linux, similar to Microsoft DHCP
Manager.  For managing KEA-DHCP 3.2.x and above, using API or local config file
operations.

%description -l ru_RU.UTF-8
Графическая утилита для GNU/Linux — аналог Microsoft DHCP Manager.  Для
управления KEA-DHCP 3.2.x и выше, используя API или работу с локальными
файлами.

%prep
%setup -n %name-v%version

%install
for language in en; do
	mkdir -p %buildroot/%_datadir/locale/$language/LC_MESSAGES/
	install -m644 kea_manager/locale/$language/LC_MESSAGES/kea-manager.mo %buildroot/%_datadir/locale/$language/LC_MESSAGES/
done

mkdir -p %buildroot/%_datadir/%name/kea_manager/{ui,util,model,tools}

cp -r kea_manager/ui/* %buildroot/%_datadir/%name/kea_manager/ui/
cp -r kea_manager/util/* %buildroot/%_datadir/%name/kea_manager/util/
cp -r kea_manager/model/* %buildroot/%_datadir/%name/kea_manager/model/

cp kea_manager/*.py %buildroot/%_datadir/%name/kea_manager/
cp tools/gen-tls-certs.sh %buildroot/%_datadir/%name/kea_manager/tools/

mkdir -p  %buildroot/%_desktopdir
cp %name.desktop %buildroot/%_desktopdir/%name.desktop

mkdir -p  %buildroot/%_iconsdir
for s in 32 64 128 256; do
    mkdir -p %buildroot/%_iconsdir/hicolor/${s}x${s}/apps/
    cp icons/%name-${s}.png %buildroot/%_iconsdir/hicolor/${s}x${s}/apps/%name.png
done

mkdir -p %buildroot/%_bindir/
cp %name.py %buildroot/%_bindir/kea-manager
chmod 755 %buildroot/%_bindir/kea-manager

%files
%_bindir/kea-manager
%_iconsdir/hicolor/*x*/apps/%name.png
%_desktopdir/%name.desktop
%_datadir/%name/kea_manager/*
%_datadir/locale/en/LC_MESSAGES/*

%changelog
* Thu Dec 24 2026 Andrey Cherepanov <cas@altlinux.org> 1.0-alt7.git9fa8422
- New snapshot.

* Wed Dec 23 2026 Anton Shevtsov <shevtsov.anton@gmail.com> 1.0-alt6.git9fa8422
- Update to upstream snapshot 9fa8422c3e02995218d07ec1844e256c9a806336.
- Detect API configuration conflicts, skip unchanged services and guard write retries.
- Preserve the selected DHCP option and its namespace, code and extra parameters.
- Pass IPv6 lease types on deletion, including IA_PD; hide the type column for IPv4.
- Read LFC .1/.2/.completed files in Kea order and retry when files rotate.
- Deduplicate leases by address across IAID, DUID and lease type changes.
- Poll statistics in a worker thread; discard stale results and avoid overlapping requests.
- Limit HTTP(S)/UNIX replies to 16 MiB and bound response time; detect truncated replies.
- Update README, English translation and regression/UI coverage (203 passing tests).

* Tue Dec 22 2026 Anton Shevtsov <shevtsov.anton@gmail.com> 1.0-alt5.gitd1a54ad
- Update to upstream snapshot d1a54adb8b6f7b7527764e7b373bc19b052f4803.
- Stage configuration files and replace atomically; restore files on partial failure.
- Preserve permissions, ownership and symlinks; retain backups if rollback fails.
- Validate effective HA TLS settings before file/API saves and validate peer URLs.
- Require a DHCPv6 endpoint for IPv6 lease requests; remove IPv4 fallback.
- Apply API configuration in a worker thread with progress and duplicate-run protection.
- Apply configuration snapshots; preserve later edits and clean up UI callbacks.
- Update documentation, translations and regression/UI coverage (173 passing tests).

* Tue Dec 22 2026 Anton Shevtsov <shevtsov.anton@gmail.com> 1.0-alt4.git7dc3075
- Update to upstream snapshot 7dc307509c2b94b75c0de91a6f79629a4895272c.
- Add global and per-peer HA TLS settings with inheritance and validation.
- Align HA action buttons and keep status layout stable during polling.
- Show hook parameter requirements and block invalid file/API saves.
- Preserve empty parameters objects required by ddns_tuning and ping_check.
- Validate required hook fields and DHCP family compatibility before writes.
- Update desktop entry, documentation and English translations.
- Extend regression and UI coverage to 164 passing tests.

* Mon Dec 21 2026 Andrey Cherepanov <cas@altlinux.org> 1.0-alt4.gita1f64ff
- New snapshot.

* Mon Dec 21 2026 Anton Shevtsov <shevtsov.anton@gmail.com> 1.0-alt3.git5430a17
- Update to upstream snapshot 5430a174d4aa19bff50149199796dde02d897b09.
- Add live HA Online indicators, HA states and partner status age.
- Poll in the background every 5 seconds via API/TLS or local UNIX socket.
- Validate running HA identity; clear stale status on errors or configuration changes.
- Stop polling on panel closure; handle missing backup status and interrupted communication.
- Update documentation and translations; extend regression/UI coverage to 149 tests.

* Fri Dec 18 2026 Anton Shevtsov <shevtsov.anton@gmail.com> 1.0-alt2.gitc162419
- Update to upstream snapshot c16241934f2414c8988d9963e1d5aa5bc163f435.
- Add shared-networks editing and validate subnet IDs across all networks.
- Fix DHCPv6 reservations (DUID/MAC, ip-addresses) and preserve existing prefixes.
- Fix mTLS endpoint settings and validate both services before applying changes.
- Add lease search, filtering, sorting, reservation creation and CSV export.
- Load leases in the background and handle empty API pages.
- Preview configuration changes; fix save-as paths and API export to a directory.
- Update documentation and translations; extend regression and UI tests (136 tests).

* Wed Dec 09 2026 Andrey Cherepanov <cas@altlinux.org> 1.0-alt2.git398f67b
- Initial build in Sisyphus (thanks Anton Shevtsov).

* Thu Aug 20 2026 Anton Shevtsov <shevtsov.anton@gmail.com> 1.0-alt1.gitb6d99f9
- fix HA hook path

* Wed Aug 12 2026 Anton Shevtsov <shevtsov.anton@gmail.com> 1.0-alt1.git6f34e67
- Add monitoring feature (python3-module-matplotlib requires)

* Wed Aug 12 2026 Anton Shevtsov <shevtsov.anton@gmail.com> 1.0-alt1.git09fc927
- 09fc927 build

* Wed Aug 05 2026 Anton Shevtsov <shevtsov.anton@gmail.com> 1.0-alt1
- First version
