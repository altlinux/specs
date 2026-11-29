%define _unpackaged_files_terminate_build 1

Name: eclipse-core-jobs
Version: 3.15.900
Release: alt1

Summary: Background job scheduling for Eclipse
License: EPL-2.0
Group: Development/Java
URL: https://eclipse.dev/eclipse/
VCS: https://github.com/eclipse-platform/eclipse.platform.git
BuildArch: noarch

Source0: %name-%version.tar
Source1: jobs.pom

BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
BuildRequires: maven-local
BuildRequires: mvn(org.eclipse.platform:org.eclipse.equinox.common)
BuildRequires: mvn(org.eclipse.platform:org.eclipse.osgi)

%description
The Eclipse job manager schedules background work and provides cancellation,
progress reporting, and mutual exclusion through scheduling rules.

%prep
%setup
cp %SOURCE1 pom.xml
sed -i 's/\.qualifier$//' \
    runtime/bundles/org.eclipse.core.jobs/META-INF/MANIFEST.MF

%build
export JAVA21_HOME=%_jvmdir/java-21-openjdk
%mvn_build -s -j

%install
%mvn_install

%files -f .mfiles-org.eclipse.core.jobs
%doc LICENSE NOTICE

%changelog
* Wed Nov 25 2026 Ivan Khanas <xeno@altlinux.org> 3.15.900-alt1
- Initial build for ALT.
