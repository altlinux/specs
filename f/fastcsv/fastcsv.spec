%define _unpackaged_files_terminate_build 1

Name: fastcsv
Version: 4.4.1
Release: alt1

Summary: Lightweight CSV library for Java
License: MIT
Group: Development/Java
URL: https://fastcsv.org/
VCS: https://github.com/osiegmar/FastCSV.git

Source0: %name-%version.tar
Source1: pom.xml

BuildArch: noarch

BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
BuildRequires: maven-local
BuildRequires: mvn(org.assertj:assertj-core)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter)
BuildRequires: mvn(tools.jackson.dataformat:jackson-dataformat-yaml)

%description
FastCSV implements CSV reading and writing with support for quoted
fields, custom delimiters and indexed access.

%prep
%setup -q
cp -p %SOURCE1 pom.xml
install -D -m 0644 LICENSE lib/src/main/resources/META-INF/LICENSE
# Maven runs the Gradle unit and integration suites together on the test classpath.
cp -a lib/src/common/java/testutil lib/src/intTest/java/blackbox \
    lib/src/intTest/java/specreader lib/src/test/java/

%build
%mvn_build -s -j

%install
%mvn_install

%files -f .mfiles-%name
%doc LICENSE

%changelog
* Sat Nov 28 2026 Ivan Khanas <xeno@altlinux.org> 4.4.1-alt1
- Initial build for ALT.
