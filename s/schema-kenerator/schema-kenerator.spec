Name: schema-kenerator
Version: 2.7.2
Release: alt1

Summary: Generate JSON Schema from Kotlin types
License: Apache-2.0
Group: Development/Java
URL: https://github.com/SMILEY4/schema-kenerator
VCS: https://github.com/SMILEY4/schema-kenerator.git

Source: %name-%version.tar
Patch: %name-%version.patch

BuildArch: noarch

BuildRequires(pre): rpm-macros-gradle
BuildRequires: xgradle
BuildRequires: java-21-openjdk-devel
BuildRequires: kotlin-gradle-plugin
BuildRequires: maven-local
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-serialization-core-jvm)
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-serialization-json-jvm)

%description
Kotlin libraries for extracting type information from serialization
descriptors and generating JSON Schema.

%prep
%setup
%autopatch -p1

# A 32-bit JVM cannot represent the upstream 4 GiB heap.
if [ "$(getconf LONG_BIT)" = 32 ]; then
    sed -i '/^org\.gradle\.jvmargs=/s/-Xmx4096M/-Xmx1g/' gradle.properties
fi

%build
%gradle_publish

%install
%gradle_register \
    --artifacts=schema-kenerator-core-,schema-kenerator-jsonschema-,schema-kenerator-serialization-
%gradle_install

%files -f .mfiles
%doc README.md LICENSE

%changelog
* Sun Nov 29 2026 Ivan Khanas <xeno@altlinux.org> 2.7.2-alt1
- Initial build for ALT.
