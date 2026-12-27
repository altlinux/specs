# If you want to suggest changes, please send PR on
# https://altlinux.space/alt-atomic/apm to altlinux branch

%define _unpackaged_files_terminate_build 1

%define libname lib%name
%define gir_name Apm
%define service_id org.altlinux.APM
%define service_id2 org.altlinux.APM2

%define sover 0.10
%define minor 0

Name: apm
Version: %sover.%minor
Release: alt1

Summary: Atomic Package Manager
License: GPL-3.0-or-later
Group: System/Configuration/Packaging
URL: https://altlinux.space/alt-atomic/apm
VCS: https://altlinux.space/alt-atomic/apm.git

ExclusiveArch: %go_arches

Source: %name-%version.tar
Source1: vendor.tar
Patch: %name-%version-%release.patch

# From v0.1.3 distrobox in optional requires
# Requires: distrobox

BuildRequires(pre): rpm-macros-golang
BuildRequires(pre): rpm-macros-systemd
BuildRequires(pre): rpm-macros-meson
BuildRequires: rpm-build-golang
BuildRequires: rpm-build-vala
BuildRequires: meson
BuildRequires: gcc-c++
BuildRequires: libapt-devel
BuildRequires: pkgconfig(appstream)
BuildRequires: vala
BuildRequires: pkgconfig(libdeser-0.2)
BuildRequires: gobject-introspection-devel
BuildRequires: gir(Deser) = 0.2
BuildRequires: pkgconfig(systemd)
BuildRequires: /proc

%description
APM is a universal application for managing both system packages
and packages from distrobox. It consolidates all functions into
a single API, provides interaction via a DBUS service, and offers
optional support for atomic images based on ALT Linux.

%package -n %libname%sover
Summary: DBus library of %name
Group: System/Libraries

%description -n %libname%sover
%summary.

%package -n %libname%sover-devel
Summary: Development files for DBus library of %name
Group: Development/Other

%description -n %libname%sover-devel
%summary.

%prep
%setup -a1
%autopatch -p1

# Fix go vendoring build
for file in $(find -name "*\[generated\]*"); do
  mv -v "$file" "${file//\[generated\]/}"
done

%build
%meson -Dprofile=prod
%meson_build

%install
%meson_install

%find_lang %name

%files -f %name.lang
%_localstatedir/%name
%_cachedir/%name
%_sysconfdir/%name
%_tmpfilesdir/%name.conf
%_bindir/%name
%_sysconfdir/dbus-1/system.d/%service_id.conf
%_unitdir/%name.service
%_datadir/dbus-1/services/%service_id.User.service
%_datadir/dbus-1/system-services/%service_id.service
%_datadir/bash-completion/completions/%name
%_datadir/fish/vendor_completions.d/%name.fish
%_datadir/zsh/site-functions/_%name
%_datadir/polkit-1/actions/%service_id.policy
%_sysconfdir/apt/apt.conf.d/99-apm-update.conf
%_datadir/apt/scripts/update-apm.lua
%_datadir/%name/grpconf.d
%doc README*

%files -n %libname%sover
%_libdir/%libname.so.%sover
%_libdir/%libname.so.%sover.%minor
%_typelibdir/%gir_name-%sover.typelib

%files -n %libname%sover-devel
%_libdir/%libname.so
%_includedir/%libname-%sover.h
%_pkgconfigdir/%libname-%sover.pc
%_vapidir/%libname-%sover.vapi
%_vapidir/%libname-%sover.deps
%_girdir/%gir_name-%sover.gir

%changelog
* Sun Dec 27 2026 Vladimir Romanov <rirusha@altlinux.org> 0.10.0-alt1
- New version: 0.10.0.
- Full release note here:
  https://altlinux.space/alt-atomic/apm/releases/tag/v0.10.0

* Mon Nov 23 2026 Vladimir Romanov <rirusha@altlinux.org> 0.9.1-alt1
- New version: 0.9.1.
- Full release note here:
  https://altlinux.space/alt-atomic/apm/releases/tag/v0.9.1

* Sun Nov 22 2026 Vladimir Romanov <rirusha@altlinux.org> 0.9.0-alt1
- New version: 0.9.0.
- Fixed metainfo expr via `${{  }}`.
- Added release type to `latest-release`.
- Added `conditions` to `variants` in `metainfo`.
- Full release note here:
  https://altlinux.space/alt-atomic/apm/releases/tag/v0.9.0

* Sun Nov 15 2026 Vladimir Romanov <rirusha@altlinux.org> 0.8.0-alt1
- New version: 0.8.0.
- Improved DBus API (`APM2`).
- Added `libapm` as symbol library for new DBus API.
- Dropped https API and WebSocker support.
- Added `metainfo` field in `branding` module.
- Fixed `release-override` in classic systems.
- Full release note here:
  https://altlinux.space/alt-atomic/apm/releases/tag/v0.8.0

* Sun Oct 25 2026 Vladimir Romanov <rirusha@altlinux.org> 0.7.1-alt1
- New version: 0.7.1.
- Reworked APT transactions around a plan/apply flow; execution now applies
  exactly the changes shown by the plan.
- Added apt-get-style selectors, glob patterns, file paths, local RPMs, and an
  idempotent mode with skipped-package reporting.
- Fixed package lookup precedence: file lookup is attempted only when no
  package matches the argument.
- APT cache state is now restored after planning, download-only operations,
  and recoverable failures.
- Fixed concurrent transaction option updates and shared package marking
  between planning and execution.
- Atomic systems are now detected by their actual OSTree or ComposeFS boot
  state; containers are excluded.
- APM no longer creates or modifies /var/lib/apm during startup.
- Base-image updates now compare the remote image ID with the parent of the
  deployed or staged image.
- `fix-nss` now normalizes GIDs of retained group overlays and reports the
  affected groups.
- `libnss-altfiles` detection now queries RPM directly.
- Branding generation now produces consistent `os-release` metadata for
  stable, nightly, variant, and NVIDIA images.
- Fixed duplicated `Nightly` branding and incorrect `ID`, `ID_LIKE`,
  `VERSION_ID`, `IMAGE_ID`, `IMAGE_VERSION`, and `CPE_NAME` values.
- Empty branding overrides now remove their corresponding fields.
- Conditional `include` entries no longer fail validation when their condition
  is set and the local target is absent.
- ALT repository and archive URLs now use rsync.altlinux.org.
- ARM64 nightly RPM builds were removed from CI.
- Full release note here:
  https://altlinux.space/alt-atomic/apm/releases/tag/v0.7.0
  https://altlinux.space/alt-atomic/apm/releases/tag/v0.7.1

* Sun Aug 16 2026 Vladimir Romanov <rirusha@altlinux.org> 0.6.3-alt1
- New version: 0.6.3.
- Fixed marking of requested packages: they are now marked before dependency
  resolution so providers win during conflicts.
- Broken-dependency behavior now matches apt-get, protecting requested
  installs.
- apm image apply gained a --force flag to skip change checks and dialogs.
- Image config is now saved only after a successful switch.
- `sync-groups`: added uid and uid_range user selectors.
- `fix-nss` now resolves UID conflicts and reports conflict counters.
- `kernel` module now copies dtb if present.
- Full release note here:
  https://altlinux.space/alt-atomic/apm/releases/tag/v0.6.3

* Sun Jul 19 2026 Vladimir Romanov <rirusha@altlinux.org> 0.6.0-alt1
- New version: 0.6.0.
- Added switch command.
- Added source command to download and install .src.rpm packages.
- Added --pretty flag for image builds with per-module progress events.
- Added --no-update flag to install command.
- Added ImageSyncGroups API via DBus and HTTP.
- Added OR filters and multi-field conditions.
- Fixed some bugs.
- Full release note here:
  https://altlinux.space/alt-atomic/apm/releases/tag/v0.6.0

* Sat Apr 25 2026 Vladimir Romanov <rirusha@altlinux.org> 0.5.0-alt1
- New version: 0.5.0.
- Added altfiles module for nss-altfiles support: split/merge /etc/passwd and
  /etc/group, patch nsswitch.conf, sync groups from YAML configs.
- Added lint module: analyze and auto-generate tmpfiles.d/sysusers.d configs,
  detect unexpected files in /run and /tmp.
- Added CLI commands: `apm system image lint`, `fix-nss`, `sync-groups`.
- Fixed LC_ALL=C env for distrobox commands (Alt/Arch/Ubuntu providers)
  to ensure consistent output parsing.
- Added APT config overrides support via `--option` / `Options` field.
- Auto-update package database if empty before install operations.
- Fixed format-type CLI flag name (was format_type).
- Added grpconf.d config directory installation.

* Sat Mar 14 2026 Vladimir Romanov <rirusha@altlinux.org> 0.4.0-alt1
- New version 0.4.0.
- Added HTTP API server (Swagger UI, WebSocker, auth via token).
- Added installing local RPM files support and resolving conflicts.
- New AppStream module for applications metainfo.
- Improved package list filtering (OR logic, protection against SQL injection)
- Added new options:
  - --format-type - show text --format via tree ot plain;
  - --output - output only specified fields;
  - --verbose - enable verbose logging to stdout;
  - --option - override APT options.
- Replaced pogreb storage with  SQLite.
- Fixed issues, improved processing of APT transactions and locks.
- Added integration tests (RPM, thread safety).

* Mon Jan 26 2026 Vladimir Romanov <rirusha@altlinux.org> 0.3.3-alt1
- v0.3.3

* Sun Jan 18 2026 Vladimir Romanov <rirusha@altlinux.org> 0.3.1-alt1
- v0.3.1

* Mon Dec 22 2025 Vladimir Romanov <rirusha@altlinux.org> 0.2.6-alt1
- v0.2.6

* Wed Dec 03 2025 Vladimir Romanov <rirusha@altlinux.org> 0.2.4-alt1
- v0.2.4

* Mon Dec 01 2025 Vladimir Romanov <rirusha@altlinux.org> 0.2.3-alt1
- v0.2.3

* Wed Nov 26 2025 Vladimir Romanov <rirusha@altlinux.org> 0.2.2-alt1
- v0.2.2

* Wed Nov 12 2025 Vladimir Romanov <rirusha@altlinux.org> 0.1.11-alt1
- v0.1.11

* Tue Nov 11 2025 Vladimir Romanov <rirusha@altlinux.org> 0.1.10-alt1
- v0.1.10

* Tue Sep 23 2025 Semen Fomchenkov <armatik@altlinux.org> 0.1.6-alt1
- v0.1.6

* Thu Aug 21 2025 Semen Fomchenkov <armatik@altlinux.org> 0.1.5-alt1
- v0.1.5

* Mon Jun 02 2025 Vladimir Vaskov <rirusha@altlinux.org> 0.1.1-alt1
- Initial build.
