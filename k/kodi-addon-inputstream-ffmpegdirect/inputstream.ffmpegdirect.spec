Name: kodi-addon-inputstream-ffmpegdirect
Version: 22.2.12
Release: alt1

Summary: FFmpeg stream addon for Kodi
License: GPLv2
Group: Video
URL: https://github.com/xbmc/inputstream.ffmpegdirect
VCS: https://github.com/xbmc/inputstream.ffmpegdirect

ExcludeArch: i586

AutoReqProv: yes, nopython

Source: %name-%version.tar

BuildRequires: cmake gcc-c++ kodi-devel
BuildRequires: libavcodec-devel libavfilter-devel libavformat-devel
BuildRequires: libavutil-devel libswscale-devel libswresample-devel
BuildRequires: libpostproc-devel bzlib-devel zlib-devel

%description
%summary

%prep
%setup

%build
%cmake
%cmake_build

%install
%cmakeinstall_std

%files
%_libdir/kodi/addons/*
%_datadir/kodi/addons/*

%changelog
* Thu Dec 24 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 22.2.12-alt1
- 22.2.12 released

* Mon Nov 02 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 22.2.10-alt1
- 22.2.10 released

* Mon Sep 28 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 22.2.8-alt1
- 22.2.8 released

* Fri Sep 04 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 22.2.7-alt1
- 22.2.7 released

* Thu Sep 03 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 22.2.6-alt1
- 22.2.6 released

* Thu Apr 30 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 22.2.4-alt1
- 22.2.4 released

* Mon Jan 12 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 21.3.8-alt2
- rebuilt with ffmpeg 8.x

* Fri Jun 20 2025 Sergey Bolshakov <sbolshakov@altlinux.org> 21.3.8-alt1
- 21.3.8 released

* Mon Jan 20 2025 Sergey Bolshakov <sbolshakov@altlinux.org> 21.3.7-alt1
- 21.3.7 released

* Fri Jan 17 2025 Sergey Bolshakov <sbolshakov@altlinux.org> 21.3.6-alt1
- 21.3.6 released

* Thu Jan 09 2025 Sergey Bolshakov <sbolshakov@altlinux.org> 21.3.5-alt2
- rebuilt with ffmpeg 7.x

* Mon Apr 08 2024 Sergey Bolshakov <sbolshakov@altlinux.org> 21.3.5-alt1
- 21.3.5 released

* Fri Sep 22 2023 Sergey Bolshakov <sbolshakov@altlinux.ru> 20.5.0-alt3
- rebuilt with recent ffmpeg

* Thu Jun 22 2023 Sergey Bolshakov <sbolshakov@altlinux.ru> 20.5.0-alt2
- rebuilt with gcc13

* Thu Nov 17 2022 Sergey Bolshakov <sbolshakov@altlinux.ru> 20.5.0-alt1
- 20.5.0 released

* Tue Jan 11 2022 Michael Shigorin <mike@altlinux.org> 19.0-alt6
- build on Elbrus as well

* Mon Oct 11 2021 Sergey Bolshakov <sbolshakov@altlinux.ru> 19.0-alt5
- 19.0-Matrix released

* Wed Feb 24 2021 Sergey Bolshakov <sbolshakov@altlinux.ru> 19.0-alt4
- updated up to 1.19.2-Matrix

* Thu Nov 12 2020 Sergey Bolshakov <sbolshakov@altlinux.ru> 19.0-alt3
- updated up to 1.17.0-Matrix

* Fri Oct 09 2020 Sergey Bolshakov <sbolshakov@altlinux.ru> 19.0-alt2
- follow addon API changes

* Mon Aug 31 2020 Sergey Bolshakov <sbolshakov@altlinux.ru> 19.0-alt1
- initial
