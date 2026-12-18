
%define sover 0
%define libkaichatcore libkaichatcore%sover
%define libkaichatwidgets libkaichatwidgets%sover

Name: kaichat
Version: 1.0.0
Release: alt1

Requires: kf6-ktextaddons

Group: Graphical desktop/KDE
Summary: Chat interface for AI models such as ollama
License: CC0-1.0 AND LGPL-2.0-or-later AND MIT AND GPL-2.0-or-later AND BSD-3-Clause
Url: https://invent.kde.org/utilities/kaichat

Source: %name-%version.tar

BuildRequires(pre): rpm-build-kf6
BuildRequires: cmake extra-cmake-modules
BuildRequires: pkgconfig(Qt6Qml)
BuildRequires: pkgconfig(Qt6TextToSpeech)
BuildRequires: kf6-kcoreaddons-devel
BuildRequires: kf6-kwidgetsaddons-devel
BuildRequires: kf6-kconfig-devel
BuildRequires: kf6-ki18n-devel
BuildRequires: kf6-kxmlgui-devel
BuildRequires: kf6-kcolorscheme-devel
BuildRequires: kf6-kdoctools-devel
BuildRequires: kf6-kiconthemes-devel
BuildRequires: kf6-kcrash-devel
BuildRequires: kf6-kwindowsystem-devel
BuildRequires: kf6-knotifyconfig-devel
BuildRequires: kf6-kio-devel
BuildRequires: kf6-sonnet-devel
BuildRequires: kf6-kstatusnotifieritem-devel
BuildRequires: kf6-knotifications-devel
BuildRequires: kf6-purpose-devel
BuildRequires: kf6-kcmutils-devel
BuildRequires: kf6-ktextaddons-devel

%description
An application that lets you chat with AI language models, either running locally
with Ollama or provided by an online AI service.

%package common
BuildArch: noarch
Summary: Common %name files
Group: System/Configuration/Other
%description common
Common %name files

%package -n %libkaichatwidgets
Group: System/Libraries
Summary: %name library
Requires: %name-common >= %EVR
%description -n %libkaichatwidgets
%name library.

%package -n %libkaichatcore
Group: System/Libraries
Summary: %name library
Requires: %name-common >= %EVR
%description -n %libkaichatcore
%name library.

%prep
%setup

%build
%K6build

%install
%K6install

%find_lang %name --with-kde

%files common -f %name.lang
%doc README.md LICENSES/*
%_datadir/qlogging-categories6/kaichat.categories

%files
%_K6bin/kaichat
%_K6plug/autogeneratetext/*plugins/*kaichat*.so
%_K6plug/autogeneratetext/*plugins/*auto*.so
%_K6plug/plasma/kcms/systemsettings_qwidgets/*auto*.so
%_K6xdgapp/*kaichat*.desktop
%_K6xdgapp/*auto*.desktop
%_K6icon/hicolor/*/*/*kaichat*
%_K6data/knotifications6/kaichat.notifyrc
%_K6cfg/*kaichat*.kcfg
%_K6xdgmime/*kaichat*.xml
%_datadir/metainfo/*kaichat*.xml

%files -n %libkaichatcore
%_K6lib/libkaichatcore.so.%sover
%_K6lib/libkaichatcore.so.*
%files -n %libkaichatwidgets
%_K6lib/libkaichatwidgets.so.%sover
%_K6lib/libkaichatwidgets.so.*

%changelog
* Tue Dec 15 2026 Sergey V Turchin <zerg@altlinux.org> 1.0.0-alt1
- new version

* Thu Jun 11 2026 Nikolay Strelkov <snk@altlinux.org> 0.7.0-alt2
- Moved libraries to libkaichatlibs package (closes: #59500).

* Thu May 21 2026 Nikolay Strelkov <snk@altlinux.org> 0.7.0-alt1
- New version 0.7.0.
- Enable build on riscv64 and loongarch64.

* Wed Feb 04 2026 Nikolay Strelkov <snk@altlinux.org> 0.6.0-alt1
- Initial build for Sisyphus
