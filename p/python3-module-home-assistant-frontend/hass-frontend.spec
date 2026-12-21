Name: python3-module-home-assistant-frontend
Version: 20261125.7
Release: alt1

Summary: Home automation platform -- frontend
License: Apache-2.0
Group: System/Servers
URL: https://www.home-assistant.io/

Source0: hass-frontend-%version.tar

Autoreqprov: yes,nopython3

BuildArch: noarch

%description
Home Assistant is a home automation platform running on Python 3.
It is able to track and control all devices at home and offer a platform
for automating control.
This package contains frontend part of Home Assistant.

%install
mkdir -p %buildroot%python3_sitelibdir/
tar xf %SOURCE0 -C %buildroot%python3_sitelibdir/

%files
%python3_sitelibdir/hass_frontend
%python3_sitelibdir/home_assistant_frontend-*-info

%changelog
* Mon Dec 21 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 20261125.7-alt1
- 20261125.7

* Wed Dec 09 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 20261125.5-alt1
- 20261125.5

* Thu Dec 03 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 20261125.4-alt1
- 20261125.4

* Tue Nov 24 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 20261028.8-alt1
- 20261028.8

* Tue Nov 17 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 20261028.6-alt1
- 20261028.6

* Tue Nov 10 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 20261028.5-alt1
- 20261028.5

* Thu Nov 05 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 20261028.4-alt1
- 20261028.4

* Tue Oct 27 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 20260930.5-alt1
- 20260930.5

* Tue Oct 20 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 20260930.4-alt1
- 20260930.4

* Thu Oct 08 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 20260930.2-alt1
- 20260930.2

* Tue Sep 01 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 20260729.7-alt1
- 20260729.7

* Thu Jul 23 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 20260527.7-alt1
- 20260527.7

* Thu Feb 05 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 20260128.6-alt1
- 20260128.6

* Mon Dec 22 2025 Sergey Bolshakov <sbolshakov@altlinux.org> 20251203.3-alt1
- 20251203.2

* Thu Dec 11 2025 Sergey Bolshakov <sbolshakov@altlinux.org> 20251203.2-alt1
- 20251203.2

* Fri Dec  5 2025 Sergey Bolshakov <sbolshakov@altlinux.org> 20251203.0-alt1
- 20251203.0

* Fri Oct 24 2025 Sergey Bolshakov <sbolshakov@altlinux.org> 20251001.4-alt1
- 20251001.4

* Wed Jan 15 2025 Sergey Bolshakov <sbolshakov@altlinux.org> 20250103.0-alt1
- 20250103.0

* Mon Nov 11 2024 Sergey Bolshakov <sbolshakov@altlinux.org> 20241106.2-alt1
- 20241106.2

* Fri Nov 08 2024 Sergey Bolshakov <sbolshakov@altlinux.org> 20241106.0-alt1
- 20241106.0

* Tue Sep 17 2024 Sergey Bolshakov <sbolshakov@altlinux.org> 20240909.1-alt1
- 20240909.1

* Thu Sep 05 2024 Sergey Bolshakov <sbolshakov@altlinux.org> 20240904.0-alt1
- 20240904.0

* Thu Jul 11 2024 Sergey Bolshakov <sbolshakov@altlinux.org> 20240710.0-alt1
- 20240710.0

* Mon Jul 08 2024 Sergey Bolshakov <sbolshakov@altlinux.org> 20240705.0-alt1
- 20240705.0

* Thu Jul 04 2024 Sergey Bolshakov <sbolshakov@altlinux.org> 20240703.0-alt1
- 20240703.0

* Wed May 08 2024 Sergey Bolshakov <sbolshakov@altlinux.org> 20240501.1-alt1
- 20240501.1

* Thu May 02 2024 Sergey Bolshakov <sbolshakov@altlinux.org> 20240501.0-alt1
- 20240501.0

* Fri Mar 15 2024 Sergey Bolshakov <sbolshakov@altlinux.ru> 20240307.0-alt1
- 20240307.0

* Wed Mar 13 2024 Sergey Bolshakov <sbolshakov@altlinux.ru> 20240306.0-alt1
- 20240306.0

* Fri Jan 19 2024 Sergey Bolshakov <sbolshakov@altlinux.ru> 20240104.0-alt1
- 2024.0104.0

* Thu Nov 02 2023 Sergey Bolshakov <sbolshakov@altlinux.ru> 20231030.1-alt1
- 20231030.1

* Thu Sep 14 2023 Sergey Bolshakov <sbolshakov@altlinux.ru> 20230911.0-alt1
- 20230911.0

* Mon Jul 10 2023 Sergey Bolshakov <sbolshakov@altlinux.ru> 20230705.1-alt1
- 20230705.1

* Wed May 10 2023 Sergey Bolshakov <sbolshakov@altlinux.ru> 20230503.3-alt1
- 20230503.3

* Fri Mar 10 2023 Sergey Bolshakov <sbolshakov@altlinux.ru> 20230309.0-alt1
- 20230309.0

* Mon Jan 23 2023 Sergey Bolshakov <sbolshakov@altlinux.ru> 20230110.0-alt1
- 20230110.0

* Wed Nov 09 2022 Sergey Bolshakov <sbolshakov@altlinux.ru> 20221108.0-alt1
- 20221108.0

* Wed Sep 14 2022 Sergey Bolshakov <sbolshakov@altlinux.ru> 20220907.2-alt1
- 20220907.2

* Wed Jul 20 2022 Sergey Bolshakov <sbolshakov@altlinux.ru> 20220707.1-alt1
- 20220707.1

* Fri Jul 15 2022 Sergey Bolshakov <sbolshakov@altlinux.ru> 20220706.0-alt1
- 20220706.0

* Tue May 17 2022 Sergey Bolshakov <sbolshakov@altlinux.ru> 20220504.1-alt1
- 20220504.1

* Tue Mar 29 2022 Sergey Bolshakov <sbolshakov@altlinux.ru> 20220301.2-alt1
- 20220301.2

* Thu Feb 10 2022 Sergey Bolshakov <sbolshakov@altlinux.ru> 20220203.0-alt1
- 20220203.0

* Tue Oct 12 2021 Sergey Bolshakov <sbolshakov@altlinux.ru> 20211007.1-alt1
- 20211007.1

* Thu Oct 07 2021 Sergey Bolshakov <sbolshakov@altlinux.ru> 20211006.0-alt1
- 20211006.0

* Fri Aug 06 2021 Sergey Bolshakov <sbolshakov@altlinux.ru> 20210804.0-alt1
- 20210804.0

* Mon Jun 21 2021 Sergey Bolshakov <sbolshakov@altlinux.ru> 20210603.0-alt1
- 20210603.0

* Tue Apr 13 2021 Sergey Bolshakov <sbolshakov@altlinux.ru> 20210407.3-alt1
- 20210407.3

* Fri Apr 09 2021 Sergey Bolshakov <sbolshakov@altlinux.ru> 20210407.2-alt1
- 20210407.2

* Tue Mar 16 2021 Sergey Bolshakov <sbolshakov@altlinux.ru> 20210302.6-alt1
- 20210302.6

* Fri Feb 19 2021 Sergey Bolshakov <sbolshakov@altlinux.ru> 20210127.7-alt1
- 20210127.7

* Fri Jan 29 2021 Sergey Bolshakov <sbolshakov@altlinux.ru> 20201229.1-alt1
- 20201229.1

* Mon Nov 23 2020 Sergey Bolshakov <sbolshakov@altlinux.ru> 20201111.2-alt1
- 20201111.2

* Mon Nov 02 2020 Sergey Bolshakov <sbolshakov@altlinux.ru> 20201021.4-alt1
- 20201021.4

* Fri Oct 16 2020 Sergey Bolshakov <sbolshakov@altlinux.ru> 20201001.2-alt1
- 20201001.2

* Wed Sep 30 2020 Sergey Bolshakov <sbolshakov@altlinux.ru> 20200918.2-alt1
- 20200918.2

* Tue Sep 22 2020 Sergey Bolshakov <sbolshakov@altlinux.ru> 20200918.0-alt1
- 20200918.0

* Tue Aug 18 2020 Sergey Bolshakov <sbolshakov@altlinux.ru> 20200811.0-alt1
- 20200811.0

* Tue Jul 21 2020 Sergey Bolshakov <sbolshakov@altlinux.ru> 20200702.1-alt1
- 20200702.1

* Tue Jul 07 2020 Sergey Bolshakov <sbolshakov@altlinux.ru> 20200702.0-alt1
- 20200702.0

* Wed Mar 04 2020 Sergey Bolshakov <sbolshakov@altlinux.ru> 20200220.5-alt1
- 20200220.5

* Wed Feb 12 2020 Sergey Bolshakov <sbolshakov@altlinux.ru> 20200130.2-alt1
- 20200130.2

* Mon Jan 20 2020 Sergey Bolshakov <sbolshakov@altlinux.ru> 20200108.2-alt1
- 20200108.2

* Thu Jan 16 2020 Sergey Bolshakov <sbolshakov@altlinux.ru> 20200108.0-alt1
- 20200108.0

* Tue Jan 14 2020 Sergey Bolshakov <sbolshakov@altlinux.ru> 20191204.1-alt1
- initial
