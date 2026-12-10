# TODO: build from sources
%define _unpackaged_files_terminate_build 1
%def_disable netstandart
%def_enable dotnet_host

%define _dotnet_major 10.0
%define _dotnet_coreversion 10.0.16
%define _dotnet_sdkversion 10.0.405

%define _dotnet_corerelease 10.0.16
%define _dotnet_corerelease1 10.0.16

#define _dotnet_sdkmanifestsrelease1 9.0.100
%define _dotnet_sdkmanifestsrelease 10.0.100
%define _dotnet_sdkrelease 10.0.405

%define _dotnet_templatesrelease %_dotnet_corerelease1
%define _dotnet_coreapprefrelease %_dotnet_corerelease
%define _dotnet_netstandartrelease 2.1.0

%define bootstrapdir %_libdir/dotnet-bootstrap-%_dotnet_major

Name: dotnet-sdk-%_dotnet_major
Version: %_dotnet_sdkversion
Release: alt1

Summary: SDK for the .NET 10

License: MIT
URL: https://github.com/dotnet/sdk
Group: Development/Other

# Source-url: https://github.com/dotnet/sdk/archive/refs/tags/v%{_dotnet_sdkversion}.tar.gz
Source: %name-%version.tar

ExclusiveArch: aarch64 x86_64

BuildRequires: rpm-build-intro

# TODO
BuildRequires(pre): rpm-macros-dotnet

BuildRequires: dotnet-bootstrap-sdk-%_dotnet_major = %_dotnet_sdkversion
#BuildRequires: dotnet-bootstrap-%_dotnet_major = %_dotnet_corerelease
#BuildRequires: dotnet-host >= %_dotnet_coreversion

BuildRequires: dotnet-apphost-pack-%_dotnet_major = %_dotnet_coreversion

# SDK unusable without dotnet CLI
Requires: dotnet-%_dotnet_major = %_dotnet_coreversion

Requires: dotnet-runtime-%_dotnet_major = %_dotnet_coreversion
Requires: dotnet-apphost-pack-%_dotnet_major = %_dotnet_coreversion
Requires: dotnet-aspnetcore-runtime-%_dotnet_major = %_dotnet_coreversion
Requires: dotnet-aspnetcore-targeting-pack-%_dotnet_major = %_dotnet_coreversion
Requires: dotnet-targeting-pack-%_dotnet_major = %version-%release

Requires: netstandard-targeting-pack-2.1 = %_dotnet_netstandartrelease

Requires: dotnet-common

# https://bugzilla.altlinux.org/49566
Requires: ca-certificates-nuget.org

AutoReq: yes,nomingw32,nomingw64,nomono,nomonolib
AutoProv: no
%filter_from_requires /^\/usr\/lib\/ld-linux-aarch64.*/d

%if_enabled dotnet_host
Provides: dotnet-sdk = %EVR
%endif


%description
SDK for the .NET runtime and libraries.

Just copying managed code now.

# Note: one for all versions
%package -n netstandard-targeting-pack-2.1
Version: %_dotnet_netstandartrelease
Release: alt1
Group: Development/Other
Summary: NETStandard.Library.Ref 2.1

AutoReq: yes,nomingw32,nomingw64,nomono,nomonolib
AutoProv: no

Conflicts: %name <= %EVR

%description -n netstandard-targeting-pack-2.1
NETStandard.Library.Ref 2.1

.NET is a development platform that you can use to build command-line
applications, microservices and modern websites. It is open source,
cross-platform and is supported by Microsoft. We hope you enjoy using it!
If you do, please consider joining the active community of developers that are
contributing to the project on GitHub (https://github.com/dotnet/core).

%package -n dotnet-targeting-pack-%_dotnet_major
Summary: .NET 6 targeting pack
Group: Development/Other
AutoReq: no
AutoProv: no

%description -n dotnet-targeting-pack-%_dotnet_major
SDK for the .NET runtime and libraries.

%prep
%setup -n sdk-%_dotnet_sdkversion

%install
mkdir -p %buildroot%_dotnet_sdk/
cp -a %bootstrapdir/sdk/%_dotnet_sdkrelease/* %buildroot%_dotnet_sdk/

# dotnet --info get RID string from this .version, line 3
cp -a %bootstrapdir/sdk/%_dotnet_sdkrelease/.version %buildroot%_dotnet_sdk/
cp -a %bootstrapdir/sdk/%_dotnet_sdkrelease/.toolsetversion %buildroot%_dotnet_sdk/

# dotnet-targeting-pack
mkdir -p %buildroot%_dotnetdir/packs/
cp -a %bootstrapdir/packs/Microsoft.NETCore.App.Ref/ %buildroot%_dotnetdir/packs/
%if_enabled netstandart
cp -a %bootstrapdir/packs/NETStandard.Library.Ref/ %buildroot%_dotnetdir/packs/
%endif

mkdir -p %buildroot%_dotnetdir/templates/%_dotnet_templatesrelease/
cp -a %bootstrapdir/templates/%_dotnet_templatesrelease/* %buildroot%_dotnetdir/templates/%_dotnet_templatesrelease/

mkdir -p %buildroot%_dotnetdir/sdk-manifests/%_dotnet_sdkmanifestsrelease/
cp -a %bootstrapdir/sdk-manifests/%_dotnet_sdkmanifestsrelease/* %buildroot%_dotnetdir/sdk-manifests/%_dotnet_sdkmanifestsrelease/

%ifdef _dotnet_sdkmanifestsrelease1
mkdir -p %buildroot%_dotnetdir/sdk-manifests/%_dotnet_sdkmanifestsrelease1/
cp -a %bootstrapdir/sdk-manifests/%_dotnet_sdkmanifestsrelease1/* %buildroot%_dotnetdir/sdk-manifests/%_dotnet_sdkmanifestsrelease1/
%endif

%ifdef _dotnet_sdkmanifestsrelease0
mkdir -p %buildroot%_dotnetdir/sdk-manifests/%_dotnet_sdkmanifestsrelease0/
cp -a %bootstrapdir/sdk-manifests/%_dotnet_sdkmanifestsrelease0/* %buildroot%_dotnetdir/sdk-manifests/%_dotnet_sdkmanifestsrelease0/
%endif

# apphost used as executable, f.i. dotnet tool install --global paket will install it in $HOME/.dotnet/tools as paket
# rewrite one with our binary
rm -f %buildroot%_dotnet_sdk/AppHostTemplate/apphost
cp %_dotnet_apphostdir/runtimes/%_dotnet_rid/native/apphost %buildroot%_dotnet_sdk/AppHostTemplate/apphost

# can't build right now this wrappers
#rm -v %buildroot%_dotnet_sdk/Roslyn/bincore/{VBCSCompiler,csc,vbc}
# bash implementation of CreateAppHost
PLACEHOLDER="c3ab8ff13720e8ad9047dd39466b3c8974e592c2fa383d4a3960714caef0c4f2"
for i in %buildroot%_dotnet_sdk/Roslyn/bincore/{VBCSCompiler,csc,vbc} ; do
    cp -v %buildroot%_dotnet_sdk/AppHostTemplate/apphost $i
    APP_DLL="$(basename $i).dll\x0"
    PADDED_APP_DLL=$(printf "%%-${#PLACEHOLDER}s" "$APP_DLL")
    subst "s|${PLACEHOLDER}|${PADDED_APP_DLL}zz|" $i
done

%files
%dir %_dotnetdir/sdk/
%_dotnet_sdk/

# TODO: standalone package
%dir %_dotnetdir/templates/
%dir %_dotnetdir/templates/%_dotnet_templatesrelease/
%_dotnetdir/templates/%_dotnet_templatesrelease/*.nupkg

%dir %_dotnetdir/sdk-manifests/
%_dotnet_sdkmanifests/
%ifdef _dotnet_sdkmanifestsrelease1
%_dotnetdir/sdk-manifests/%_dotnet_sdkmanifestsrelease1/
%endif
%ifdef _dotnet_sdkmanifestsrelease0
%_dotnetdir/sdk-manifests/%_dotnet_sdkmanifestsrelease0/
%endif


%files -n dotnet-targeting-pack-%_dotnet_major
%_dotnetdir/packs/Microsoft.NETCore.App.Ref/

%if_enabled netstandart
%files -n netstandard-targeting-pack-2.1
%dir %_dotnetdir/
%dir %_dotnetdir/packs/
%dir %_dotnetdir/packs/NETStandard.Library.Ref/
%_dotnetdir/packs/NETStandard.Library.Ref/%_dotnet_netstandartrelease/
%endif

%changelog
* Wed Dec 09 2026 Vitaly Lipatov <lav@altlinux.ru> 10.0.405-alt1
- .NET SDK 10.0.405
- use upstream source directory name during unpack.
- fixes:
  + CVE-2026-133284: .NET Security Feature Bypass Vulnerability
  + CVE-2026-133298: ASP.NET Core Denial of Service Vulnerability
  + CVE-2026-133290: ASP.NET Core Elevation of Privilege Vulnerability
  + CVE-2026-133291: ASP.NET Core Denial of Service Vulnerability
  + CVE-2026-136581: ASP.NET Core Denial of Service Vulnerability
  + CVE-2026-136568: ASP.NET Core Denial of Service Vulnerability
  + CVE-2026-133295: ASP.NET Core Denial of Service Vulnerability
  + CVE-2026-136567: NuGet Client Remote Code Execution Vulnerability
  + CVE-2026-133296: ASP.NET Core Denial of Service Vulnerability
  + CVE-2026-133301: .NET Security Feature Bypass Vulnerability
  + CVE-2026-133288: ASP.NET Core Denial of Service Vulnerability
  + CVE-2026-133292: ASP.NET Core Denial of Service Vulnerability
  + CVE-2026-133299: ASP.NET Core Denial of Service Vulnerability
  + CVE-2026-133285: .NET Denial of Service Vulnerability
  + CVE-2026-128145: .NET Denial of Service Vulnerability
  + CVE-2026-133297: ASP.NET Core Information Disclosure Vulnerability
  + CVE-2026-133286: .NET Denial of Service Vulnerability
  + CVE-2026-133287: .NET Information Disclosure Vulnerability
  + CVE-2026-136570: .NET Denial of Service Vulnerability
  + CVE-2026-133289: ASP.NET Core Denial of Service Vulnerability
  + CVE-2026-133293: .NET Remote Code Execution Vulnerability
  + CVE-2026-135352: fix Microsoft QUIC Remote Code Execution Vulnerability
  + CVE-2026-139922: fix Microsoft QUIC Remote Code Execution Vulnerability
  + CVE-2026-114146: ASP.NET Core Elevation of Privilege Vulnerability
  + CVE-2026-109475: .NET Denial of Service Vulnerability
  + CVE-2026-114147: ASP.NET Core Denial of Service Vulnerability
  + CVE-2026-105544: .NET Elevation of Privilege Vulnerability
  + CVE-2026-114149: ASP.NET Core Denial of Service Vulnerability
  + CVE-2026-114151: fix Visual Studio Remote Code Execution Vulnerability
  + CVE-2026-114152: fix Visual Studio Remote Code Execution Vulnerability
  + CVE-2026-114154: ASP.NET Core Denial of Service Vulnerability
  + CVE-2026-109476: ASP.NET Core Information Disclosure Vulnerability
  + CVE-2026-118745: fix Visual Studio Remote Code Execution Vulnerability
  + CVE-2026-114155: .NET Elevation of Privilege Vulnerability
  + CVE-2026-70175: ASP.NET Core Elevation of Privilege Vulnerability
  + CVE-2026-118747: .NET Denial of Service Vulnerability
  + CVE-2026-114157: ASP.NET Core Security Feature Bypass Vulnerability
  + CVE-2026-114158: fix Visual Studio Remote Code Execution Vulnerability
  + CVE-2026-114159: fix Visual Studio Remote Code Execution Vulnerability
  + CVE-2026-118741: ASP.NET Core Elevation of Privilege Vulnerability
* Thu Oct 29 2026 Vitaly Lipatov <lav@altlinux.ru> 10.0.403-alt1
- update to 10.0.403
- fixes:
  + CVE-2026-111497: fix Brotli decoder out-of-bounds write.
  + CVE-2026-70197: fix Windows SocketAsyncEventArgs memory corruption.
  + CVE-2026-102870: fix Blazor WebAssembly debugger remote code execution.
  + CVE-2026-114148: fix Linux .NET tarball ownership.

* Thu Oct 15 2026 Vitaly Lipatov <lav@altlinux.ru> 10.0.402-alt1
- .NET SDK 10.0.402
- security fixes:
  + CVE-2026-66822, GHSA-wxxw-5cvc-53j7: .NET and Visual Studio Information Disclosure Vulnerability
  + CVE-2026-58280, GHSA-mc4q-93x5-f6hj: .NET and Visual Studio Denial of Service Vulnerability
  + CVE-2026-69651, GHSA-3rxq-g8rj-r2cf: .NET and Visual Studio Denial of Service Vulnerability
  + CVE-2026-96958, GHSA-r955-8q5j-3h83: .NET and Visual Studio Denial of Service Vulnerability
  + CVE-2026-96960, GHSA-7hqp-7c5m-4vq6: .NET and Visual Studio Denial of Service Vulnerability
  + CVE-2026-96959, GHSA-c399-9853-6jmj: .NET and Visual Studio Denial of Service Vulnerability
  + CVE-2026-84008, GHSA-846f-f764-76mx: .NET Denial of Service Vulnerability
  + CVE-2026-70174, GHSA-f749-vhgx-39h6: .NET and Visual Studio Remote Code Execution Vulnerability
  + CVE-2026-87697, GHSA-c27m-942f-rcfh: .NET and Visual Studio Remote Code Execution Vulnerability
  + CVE-2026-70035, GHSA-4j9v-h7pp-725h: .NET and Visual Studio Remote Code Execution Vulnerability
  + CVE-2026-83520, GHSA-4w5f-7jp2-w48g: .NET and Visual Studio Remote Code Execution Vulnerability
  + CVE-2026-96229, GHSA-5qr9-xxm9-6cmq: .NET and Visual Studio Information Disclosure Vulnerability
  + CVE-2026-96232, GHSA-f8qh-mqg4-9939: .NET and Visual Studio Information Disclosure Vulnerability
  + CVE-2026-96234, GHSA-fq6x-pvr9-888r: .NET and Visual Studio Information Disclosure Vulnerability
  + CVE-2026-70007, GHSA-pfwj-2f93-rf42: .NET and Visual Studio Remote Code Execution Vulnerability
  + CVE-2026-96224, GHSA-xq57-crx4-g373: .NET and Visual Studio Remote Code Execution Vulnerability
  + CVE-2026-96235, GHSA-g44w-h65v-4cw9: .NET and Visual Studio Remote Code Execution Vulnerability
  + CVE-2026-85363, GHSA-f63g-mx39-3r38: .NET and Visual Studio Remote Code Execution Vulnerability
  + CVE-2026-96233, GHSA-87vj-4hqv-22p9: .NET and Visual Studio Denial of Service Vulnerability
  + CVE-2026-70175, GHSA-x3vp-85cm-q97r: ASP.NET Core Elevation of Privilege Vulnerability
  + CVE-2026-70196, GHSA-57xr-hfxx-jw5x: ASP.NET Core Denial of Service Vulnerability
  + CVE-2026-70179, GHSA-vrrp-6v32-2p8g: ASP.NET Core Elevation of Privilege Vulnerability
  + CVE-2026-70181, GHSA-w5qq-qrpp-rf4c: ASP.NET Core Denial of Service Vulnerability
  + CVE-2026-70161: .NET SDK Elevation of Privilege Vulnerability
  + CVE-2026-70165: .NET SDK Elevation of Privilege Vulnerability
  + CVE-2026-70190: .NET SDK Elevation of Privilege Vulnerability
  + CVE-2026-96238: .NET SDK Security Feature Bypass Vulnerability
  + CVE-2026-96237: .NET SDK Remote Code Execution Vulnerability
  + CVE-2026-70159, GHSA-334f-vvp4-7g6p: ASP.NET Core Denial of Service Vulnerability
  + CVE-2026-70186, GHSA-mf4x-w4gh-4656: ASP.NET Core Denial of Service Vulnerability
  + CVE-2026-105016, GHSA-5gjq-3f94-rcf7: Microsoft QUIC Remote Code Execution Vulnerability
  + CVE-2026-85790, GHSA-2mxg-prvg-9jfg: .NET Information Disclosure Vulnerability
  + CVE-2026-70162, GHSA-2fmv-rv2c-59x7: .NET Denial of Service Vulnerability
  + CVE-2026-70183, GHSA-494h-xx7x-5frh: ASP.NET Core Security Feature Bypass Vulnerability
  + CVE-2026-88092, GHSA-rv87-ccxw-8ggf: ASP.NET Core Security Feature Bypass Vulnerability
  + CVE-2026-70188, GHSA-fpq8-4vhr-rcxx: ASP.NET Core Security Feature Bypass Vulnerability
  + CVE-2026-96957: .NET SDK Security Feature Bypass Vulnerability
  + CVE-2026-96230, GHSA-qjpx-jqm5-h2c4: ASP.NET Core Remote Code Execution Vulnerability
  + CVE-2026-92707: ASP.NET Core Denial of Service Vulnerability
  + CVE-2026-96231, GHSA-2j93-m82w-73j2: .NET and Visual Studio Elevation of Privilege Vulnerability
  + CVE-2026-96225, GHSA-w6wh-p4g7-mpj2: .NET and Visual Studio Elevation of Privilege Vulnerability
  + CVE-2026-70197, GHSA-4mpw-cpwj-hxxj: .NET and Visual Studio Remote Code Execution Vulnerability
  + CVE-2026-96236, GHSA-f4g7-52wc-p8x7: ASP.NET Core Denial of Service Vulnerability
  + CVE-2026-102870, GHSA-g27p-qf6j-c96c: ASP.NET Core Remote Code Execution Vulnerability

* Sat Sep 26 2026 Vitaly Lipatov <lav@altlinux.ru> 10.0.401-alt1
- .NET SDK 10.0.401
- fixed CVEs:
 + CVE-2026-69439: .NET and Visual Studio Elevation of Privilege Vulnerability
 + CVE-2026-71328: .NET and Visual Studio Remote Code Execution Vulnerability
 + CVE-2026-69522: .NET and Visual Studio Remote Code Execution Vulnerability
 + CVE-2026-69304: ASP.NET Core Denial of Service Vulnerability
 + CVE-2026-58649: .NET Information Disclosure Vulnerability
 + CVE-2026-69806: .NET Elevation of Privilege Vulnerability

* Mon Aug 31 2026 Vitaly Lipatov <lav@altlinux.ru> 10.0.400-alt1
- .NET SDK 10.0.400
- fixed CVEs:
 + CVE-2026-62898: .NET Information Disclosure Vulnerability
 + CVE-2026-62899: .NET Security Feature Bypass Vulnerability
 + CVE-2026-62900: .NET Information Disclosure Vulnerability
 + CVE-2026-62901: .NET Denial of Service Vulnerability
 + CVE-2026-62886: .NET Elevation of Privilege Vulnerability
 + CVE-2026-62871: .NET Elevation of Privilege Vulnerability
 + CVE-2026-70354: .NET Core Remote Code Execution Vulnerability
 + CVE-2026-62902: .NET Information Disclosure Vulnerability
 + CVE-2026-62897: .NET Remote Code Execution Vulnerability
 + CVE-2026-62909: .NET Elevation of Privilege Vulnerability
 + CVE-2026-50651: .NET Denial of Service Vulnerability
 + CVE-2026-50526: .NET Tampering Vulnerability
 + CVE-2026-50524: .NET Denial of Service Vulnerability
 + CVE-2026-50646: .NET Remote Code Execution Vulnerability
 + CVE-2026-50649: .NET Remote Code Execution Vulnerability
 + CVE-2026-50650: .NET Elevation of Privilege Vulnerability
 + CVE-2026-56158: .NET Remote Code Execution Vulnerability
 + CVE-2026-47302: .NET Denial of Service Vulnerability
 + CVE-2026-50648: .NET Denial of Service Vulnerability
 + CVE-2026-50527: .NET Denial of Service Vulnerability
 + CVE-2026-47304: .NET Security Feature Bypass Vulnerability
 + CVE-2026-50525: .NET Denial of Service Vulnerability
 + CVE-2026-57108: .NET Denial of Service Vulnerability
 + CVE-2026-50528: .NET Security Feature Bypass Vulnerability
 + CVE-2026-50659: .NET Spoofing Vulnerability
 + CVE-2026-47300: .NET Elevation of Privilege Vulnerability
 + CVE-2026-47303: .NET Elevation of Privilege Vulnerability
 + CVE-2026-45591: ASP.NET Core Denial of Service Vulnerability
 + CVE-2026-45491: .NET Elevation of Privilege Vulnerability
 + CVE-2026-45490: .NET Elevation of Privilege Vulnerability
 + CVE-2026-32177: .NET Denial of Service Vulnerability
 + CVE-2026-35433: .NET Elevation of Privilege Vulnerability
 + CVE-2026-32175: .NET Core Tampering Vulnerability
 + CVE-2026-42899: ASP.NET Core Denial of Service Vulnerability
 + CVE-2026-40372: ASP.NET Core Security Feature Bypass Vulnerability
 + CVE-2026-26171: .NET Denial of Service Vulnerability
 + CVE-2026-32203: .NET Denial of Service Vulnerability
 + CVE-2026-33116: .NET Denial of Service Vulnerability
 + CVE-2026-32178: .NET Spoofing Vulnerability
- Filter the invalid aarch64 apphost loader requirement.

* Sat Apr 04 2026 Vitaly Lipatov <lav@altlinux.ru> 10.0.201-alt1
- .NET SDK 10.0.201

* Sat Apr 04 2026 Vitaly Lipatov <lav@altlinux.ru> 10.0.200-alt1
- .NET SDK 10.0.200

* Tue Nov 18 2025 Vitaly Lipatov <lav@altlinux.ru> 10.0.100.rel-alt1
- .NET SDK 10.0.100 release

* Tue Oct 28 2025 Vitaly Lipatov <lav@altlinux.ru> 10.0.100.rc2-alt1
- .NET SDK 10.0.100 rc 2
- initial build for ALT Sisyphus
