%define xdg_name com.vzhd1701.gridplayer

%def_with check

%ifarch %ix86
%def_with ignore_tests
%endif

Name: gridplayer
Version: 0.6.0
Release: alt1

Summary: Play videos side-by-side

License: GPL-3.0-or-later
Group: Video
URL: https://pypi.org/project/gridplayer
VCS: https://github.com/vzhd1701/gridplayer

Source: %name-%version.tar
Patch: %name-%version-%release.patch
Patch1: alt-add-russian-to-desktop-file.patch

Requires: vlc

BuildArch: noarch

BuildRequires: rpm-build-python3
BuildRequires: python3(uv_build)

# for scripts/linux_meta/build.sh
BuildRequires: /usr/bin/appstream-util
BuildRequires: /usr/bin/desktop-file-validate
BuildRequires: python3(keepachangelog)

%if_with check
BuildRequires: python3(PyQt6)
BuildRequires: python3(pycountry)
BuildRequires: python3(pydantic_extra_types)
BuildRequires: python3(pytest_mock)
BuildRequires: python3(requests)
BuildRequires: python3(yt_dlp)
BuildRequires: streamlink
BuildRequires: libvlc
BuildRequires: /proc
%endif

%description
Simple media player that can play multiple videos at the same time, with MPV or
VLC. You can play as many videos as you like, the only limit is your hardware.
It supports all video formats that MPV and VLC support (which is all of them).
You can save your playlist retaining information about the position, sound
volume, loops, aspect ratio, etc.

%package -n python3-module-%name
Summary: Python module for %name
Group: Development/Python3

%filter_from_requires /python3(Foundation)/d
%filter_from_requires /python3(objc)/d
%filter_from_requires /python3(winrt.*)/d

%filter_from_requires /python3(streamlink.*)/d
Requires: streamlink

%description -n python3-module-%name
Simple media player that can play multiple videos at the same time, with MPV or
VLC. You can play as many videos as you like, the only limit is your hardware.
It supports all video formats that MPV and VLC support (which is all of them).
You can save your playlist retaining information about the position, sound
volume, loops, aspect ratio, etc.

This package contains Python module for %name.

%prep
%setup
%autopatch -p1

# fix README.md
sed -i 's|https://raw.githubusercontent.com/vzhd1701/gridplayer/master/resources/||g;
	s|https://github.com/vzhd1701/gridplayer/blob/master/||g;
	s|scripts/screenshots/||g' README.md

# fix build appdata.xml
sed -i 's|^uv run --frozen |%__python3 |' scripts/linux_meta/build.sh

%build
%pyproject_build

scripts/linux_meta/build.sh

%install
%pyproject_install

mkdir -p %buildroot%_datadir
cp -ar build/meta/icons %buildroot%_datadir
install -Dm0644 build/meta/%xdg_name.desktop %buildroot%_desktopdir/%xdg_name.desktop
install -Dm0644 build/meta/%xdg_name.appdata.xml %buildroot%_datadir/metainfo/%xdg_name.appdata.xml
install -Dm0644 build/meta/%xdg_name.xml %buildroot%_datadir/mime/packages/%xdg_name.xml

%check
%pyproject_run_pytest %{?_with_ignore_tests: \
    --ignore="tests/test_cookie_store_list.py" \
    --ignore="tests/test_frame_reader.py" \
    --ignore="tests/test_mpv_driver.py" \
    --ignore="tests/test_mpv_window_view.py" \
    --ignore="tests/test_settings_cookies.py" \
    --ignore="tests/test_video_driver_sw_sp.py" \
    --ignore="tests/test_video_frame_vlc_sw.py" \
    --ignore="tests/test_video_surface_sw.py"}

%files
%_bindir/%name
%_desktopdir/%xdg_name.desktop
%_iconsdir/hicolor/*/*/%{xdg_name}*
%_datadir/metainfo/%xdg_name.appdata.xml
%_datadir/mime/packages/%xdg_name.xml

%files -n python3-module-%name
%doc LICENSE *.md resources/public scripts/screenshots/CREDITS.md
%python3_sitelibdir/%name
%python3_sitelibdir/%{pyproject_distinfo %name}

%changelog
* Sun Dec 06 2026 Alexander Kovalev <alexvk@altlinux.org> 0.6.0-alt1
- New version 0.6.0.
- Update to commit 0d87a1bd.

* Mon Aug 17 2026 Alexander Kovalev <alexvk@altlinux.org> 0.5.5-alt1
- Initial build for ALT.
- Update to commit 8021d3d.
