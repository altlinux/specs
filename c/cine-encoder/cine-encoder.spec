%define _unpackaged_files_terminate_build 1
%define _stripped_files_terminate_build 1

%def_with check

Name: cine-encoder
Version: 5.0.0
Release: alt1

Summary: Application for transcoding multimedia files
License: GPL-3.0-or-later
Group: Video
Url: https://github.com/CineEncoder/cine-encoder

Source: %name-%version.tar

BuildRequires(pre): rpm-macros-cmake

BuildRequires: cmake
BuildRequires: gcc-c++
BuildRequires: pkgconfig(libavcodec)
BuildRequires: pkgconfig(libavformat)
BuildRequires: pkgconfig(libavfilter)
BuildRequires: pkgconfig(libswscale)
BuildRequires: pkgconfig(libswresample)
BuildRequires: pkgconfig(gtk+-3.0)
BuildRequires: pkgconfig(gstreamer-app-1.0)

%if_with check
BuildRequires: ctest
%endif

%description
Cine Encoder is a native video and audio converter. Use it to prepare web
deliveries, create editing intermediates, or convert a folder of media with
consistent export settings. The desktop apps share a C++ encoding engine that
calls FFmpeg libraries directly.

Features:

* Video encoding. Set quality or bitrate, crop, resize, change frame rate
  and apply filters. Supported software encoders offer two-pass average
  bitrate encoding. Advanced settings expose encoder-specific FFmpeg options.
* Audio and subtitles. Select source tracks, import external audio or
  subtitles, and choose whether to encode, copy or omit tracks. Audio-only
  output is available.
* Presets and batches. Start with a built-in preset or save your own.
  Reorder jobs, choose output folders, pause or resume a batch, and inspect
  progress and logs. Finished outputs get unique names to avoid overwrites.
* Media inspection. Preview sources, inspect tracks and set per-file In/Out
  ranges before encoding. Preview and export can support different formats
  because they use different playback and encoding components.
* Color and metadata. Set color parameters and edit static HDR10 mastering
  metadata, including MaxCLL and MaxFALL. In stream copy, HDR edits affect
  supported container metadata without rewriting existing bitstream SEI.
  HDR10+ and Dolby Vision metadata editing are outside this workflow.

%prep
%setup

%build
%cmake \
%if_with check
      -DBUILD_TESTING=ON
%else
      -DBUILD_TESTING=OFF
%endif
%cmake_build

%install
%cmake_install

%check
%ctest -E "playback|gtk_presets"

%files
%doc AUTHORS LICENSE README.md images docs/ABOUT
%_bindir/cine_encoder
%_desktopdir/cine-encoder.desktop
%_iconsdir/hicolor/64x64/apps/cine-encoder.png
%_iconsdir/hicolor/scalable/apps/cine-encoder.svg

%changelog
* Sat Dec 05 2026 Nikolay Strelkov <snk@altlinux.org> 5.0.0-alt1
- New version 5.0.0.

* Sat Nov 15 2025 Nikolay Strelkov <snk@altlinux.org> 3.5.5-alt1
- Initial build for Sisyphus

