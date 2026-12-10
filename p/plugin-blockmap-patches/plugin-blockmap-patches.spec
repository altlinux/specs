%define _unpackaged_files_terminate_build 1
%define blockmap_gradle_args -PblockmapVersion=%version -Dorg.gradle.java.home=%_jvmdir/java-21-openjdk

Name: plugin-blockmap-patches
Version: 1.0.10
Release: alt2

Summary: JetBrains Blockmap library for incremental updates
License: Apache-2.0
Group: Development/Java
URL: https://github.com/JetBrains/plugin-blockmap-patches
VCS: https://github.com/JetBrains/plugin-blockmap-patches.git

Source0: %name-%version.tar
Patch0: %name-system.patch

BuildArch: noarch

BuildRequires(pre): rpm-macros-gradle
BuildRequires: xgradle
BuildRequires: java-21-openjdk-devel
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-gradle-plugin)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-stdlib)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-test)
BuildRequires: mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-api)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires: mvn(org.junit.platform:junit-platform-launcher)

%description
JetBrains Blockmap chunks files using the FastCDC algorithm and produces
metadata for incremental plugin updates.

%prep
%setup -q
%autopatch -p1

%build
%gradle_publish %blockmap_gradle_args

%install
%gradle_register --artifacts=blockmap-
%gradle_install

%check
%gradle_check %blockmap_gradle_args

%files -f .mfiles
%doc LICENSE

%changelog
* Tue Dec 08 2026 Ivan Khanas <xeno@altlinux.org> 1.0.10-alt2
- Fix FTBFS: raise Kotlin language and API levels to 2.2.

* Thu Nov 26 2026 Ivan Khanas <xeno@altlinux.org> 1.0.10-alt1
- Initial build for ALT.
