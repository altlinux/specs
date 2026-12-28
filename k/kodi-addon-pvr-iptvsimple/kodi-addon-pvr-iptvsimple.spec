Name: kodi-addon-pvr-iptvsimple
Version: 22.7.1
Release: alt1

Summary: IPTVSimple addon for Kodi
License: GPLv2
Group: Video
URL: https://github.com/kodi-pvr/pvr.iptvsimple
VCS: https://github.com/kodi-pvr/pvr.iptvsimple

ExcludeArch: i586

Source: %name-%version.tar

BuildRequires: cmake gcc-c++ kodi-devel
BuildRequires: libpugixml-devel liblzma-devel zlib-devel
BuildRequires: nlohmann-json-devel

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
%_libdir/kodi/addons/pvr.iptvsimple
%_datadir/kodi/addons/pvr.iptvsimple

%changelog
* Mon Dec 28 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 22.7.1-alt1
- 22.7.1 released

* Wed Oct 07 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 22.6.5-alt1
- 22.6.5 released

* Fri Sep 04 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 22.6.4-alt1
- 22.6.4 released

* Mon Jul 07 2025 Sergey Bolshakov <sbolshakov@altlinux.org> 21.11.0-alt1
- 21.11.0 released

* Mon Feb 10 2025 Sergey Bolshakov <sbolshakov@altlinux.org> 21.10.2-alt1
- 21.10.2 released

* Mon Jan 20 2025 Sergey Bolshakov <sbolshakov@altlinux.org> 21.10.1-alt1
- 21.10.1 released

* Tue Nov 05 2024 Sergey Bolshakov <sbolshakov@altlinux.org> 21.10.0-alt1
- 21.10.0 released

* Tue Oct 29 2024 Sergey Bolshakov <sbolshakov@altlinux.org> 21.9.4-alt1
- 21.9.4 released

* Thu Oct 10 2024 Sergey Bolshakov <sbolshakov@altlinux.org> 21.9.3-alt1
- 21.9.3 released

* Wed Oct 09 2024 Sergey Bolshakov <sbolshakov@altlinux.org> 21.9.2-alt1
- 21.9.2 released

* Mon Oct 07 2024 Sergey Bolshakov <sbolshakov@altlinux.org> 21.9.1-alt1
- 21.9.1 released

* Tue Sep 17 2024 Sergey Bolshakov <sbolshakov@altlinux.org> 21.8.7-alt1
- 21.8.7 released

* Thu Aug 29 2024 Sergey Bolshakov <sbolshakov@altlinux.org> 21.8.6-alt1
- 21.8.6 released

* Tue Jul 30 2024 Sergey Bolshakov <sbolshakov@altlinux.org> 21.8.5-alt1
- 21.8.5 released

* Thu Apr 18 2024 Sergey Bolshakov <sbolshakov@altlinux.org> 21.8.4-alt1
- 21.8.4 released

* Mon Apr 08 2024 Sergey Bolshakov <sbolshakov@altlinux.org> 21.8.3-alt1
- 21.8.3 released

* Wed Nov 08 2023 Sergey Bolshakov <sbolshakov@altlinux.ru> 20.13.0-alt1
- 20.13.0 released

* Tue Oct 24 2023 Sergey Bolshakov <sbolshakov@altlinux.ru> 20.11.1-alt1
- 20.11.1 released

* Mon Aug 28 2023 Sergey Bolshakov <sbolshakov@altlinux.ru> 20.11.0-alt1
- 20.11.0 released

* Tue May 02 2023 Sergey Bolshakov <sbolshakov@altlinux.ru> 20.10.1-alt1
- 20.10.1 released

* Thu Apr 27 2023 Sergey Bolshakov <sbolshakov@altlinux.ru> 20.10.0-alt1
- 20.10.0 released

* Thu Mar 23 2023 Sergey Bolshakov <sbolshakov@altlinux.ru> 20.9.1-alt1
- 20.9.1 released

* Wed Mar 22 2023 Sergey Bolshakov <sbolshakov@altlinux.ru> 20.9.0-alt1
- 20.9.0 released

* Tue Feb 14 2023 Sergey Bolshakov <sbolshakov@altlinux.ru> 20.8.1-alt1
- 20.8.1 released

* Tue Feb 07 2023 Sergey Bolshakov <sbolshakov@altlinux.ru> 20.7.0-alt1
- 20.7.0 released

* Mon Jan 16 2023 Sergey Bolshakov <sbolshakov@altlinux.ru> 20.6.1-alt1
- 20.6.1 released

* Tue Nov 15 2022 Sergey Bolshakov <sbolshakov@altlinux.ru> 20.6.0-alt1
- 20.6.0 released

* Tue Jan 11 2022 Michael Shigorin <mike@altlinux.org> 19.0-alt6
- build on Elbrus as well

* Mon Oct 11 2021 Sergey Bolshakov <sbolshakov@altlinux.ru> 19.0-alt5
- 19.0-Matrix released

* Wed Feb 24 2021 Sergey Bolshakov <sbolshakov@altlinux.ru> 19.0-alt4
- updated up to 7.4.2-Matrix

* Thu Nov 12 2020 Sergey Bolshakov <sbolshakov@altlinux.ru> 19.0-alt3
- updated up to 7.0.0-Matrix

* Fri Oct 09 2020 Sergey Bolshakov <sbolshakov@altlinux.ru> 19.0-alt2
- follow addon API changes

* Mon Aug 31 2020 Sergey Bolshakov <sbolshakov@altlinux.ru> 19.0-alt1
- updated for kodi 19.0 Matrix

* Fri Feb 01 2019 Sergey Bolshakov <sbolshakov@altlinux.ru> 18.0-alt1
- updated for Leia

* Wed Mar 21 2018 Igor Vlasenko <viy@altlinux.ru> 17.0-alt2
- NMU: added URL

* Mon Feb 06 2017 Anton Farygin <rider@altlinux.ru> 17.0-alt1
- new version

* Mon Nov 28 2016 Anton Farygin <rider@altlinux.ru> 16.0-alt1
- initial build for ALT
