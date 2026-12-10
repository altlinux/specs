%define _unpackaged_files_terminate_build 1

# Allow deeply nested Avro tests to run on 32-bit x86
%ifarch %ix86
%define test_jvm_opts -DargLine=-Xss2m
%endif

Name:           jackson-dataformats-binary
Version:        2.23.0
Release:        alt1
Summary:        Jackson standard binary data format backends

License:        Apache-2.0
Group:          Development/Java
URL:            https://github.com/FasterXML/jackson-dataformats-binary
VCS:            https://github.com/FasterXML/jackson-dataformats-binary.git
BuildArch:      noarch

Source0:        %name-%version.tar

BuildRequires(pre):  rpm-macros-java
BuildRequires:  jpackage-default
BuildRequires:  maven-local

BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-annotations)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-core)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)
BuildRequires:  mvn(com.fasterxml.jackson:jackson-base:pom:)
BuildRequires:  mvn(com.google.code.maven-replacer-plugin:replacer)
BuildRequires:  mvn(junit:junit)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(org.jacoco:jacoco-maven-plugin)
BuildRequires:  mvn(org.apiguardian:apiguardian-api)
BuildRequires:  mvn(org.moditect:moditect-maven-plugin)
BuildRequires:  mvn(ch.qos.logback:logback-classic)
BuildRequires:  mvn(com.squareup:protoparser)
BuildRequires:  mvn(org.assertj:assertj-core)
BuildRequires:  mvn(org.apache.avro:avro)
BuildRequires:  mvn(com.amazon.ion:ion-java)
BuildRequires:  mvn(org.hamcrest:hamcrest)
BuildRequires:  mvn(org.apache.maven.plugins:maven-shade-plugin)

%description
Parent pom for Jackson binary dataformats.

%javadoc_package

%package -n     jackson-dataformat-avro
Group:          Development/Java
Summary:        Support for reading and writing AVRO-encoded data via Jackson abstractions

%description -n jackson-dataformat-avro
Jackson extension component for reading and writing data encoded using Apache
Avro data format. Project adds necessary abstractions on top to make things
work with other Jackson functionality. It relies on standard Avro library for
Avro Schema handling, and some parts of deserialization/serialization.

%package -n     jackson-dataformat-protobuf
Group:          Development/Java
Summary:        Support for reading and writing protobuf-encoded data via Jackson abstractions

%description -n jackson-dataformat-protobuf
Jackson extension component for reading and writing Protobuf encoded data
(see protobuf encoding spec). This project adds necessary abstractions on top
to make things work with other Jackson functionality; mostly just low-level
Streaming components (JsonFactory, JsonParser, JsonGenerator).

%package -n     jackson-dataformat-ion
Summary:        Jackson data format module for Amazon Ion
Group:          Development/Java

%description -n jackson-dataformat-ion
Jackson data format module for reading and writing Amazon Ion data.

%package -n     jackson-dataformat-cbor
Group:          Development/Java
Summary:        Support for reading and writing Concise Binary Object Representation

%description -n jackson-dataformat-cbor
Jackson data format module that supports reading and writing CBOR ("Concise
Binary Object Representation") encoded data. Module extends standard Jackson
streaming API (JsonFactory, JsonParser, JsonGenerator), and as such works
seamlessly with all the higher level data abstractions (data binding, tree
model, and pluggable extensions).

%package -n     jackson-dataformat-smile
Group:          Development/Java
Summary:        Support for reading and writing Smile encoded data using Jackson abstractions

%description -n jackson-dataformat-smile
This Jackson extension handles reading and writing of data encoded in Smile
data format ("binary JSON"). It extends standard Jackson streaming API
(JsonFactory, JsonParser, JsonGenerator), and as such works seamlessly with
all the higher level data abstractions (data binding, tree model, and
pluggable extensions).

%prep
%setup

%pom_remove_plugin -r :gradle-module-metadata-maven-plugin
%pom_remove_plugin -r :cyclonedx-maven-plugin

%pom_change_dep org.hamcrest:hamcrest-all org.hamcrest:hamcrest ion

%pom_add_dep -r org.apiguardian:apiguardian-api:test

%build
%mvn_build -s %{?test_jvm_opts:-- %test_jvm_opts}

%install
%mvn_install

%files -f .mfiles-jackson-dataformats-binary
%doc README.md release-notes/*
%doc LICENSE

%files -n jackson-dataformat-avro -f .mfiles-jackson-dataformat-avro
%doc avro/README.md avro/release-notes/*
%doc LICENSE

%files -n jackson-dataformat-protobuf -f .mfiles-jackson-dataformat-protobuf
%doc protobuf/README.md protobuf/release-notes/*
%doc LICENSE

%files -n jackson-dataformat-ion -f .mfiles-jackson-dataformat-ion
%doc ion/README.md
%doc LICENSE

%files -n jackson-dataformat-cbor -f .mfiles-jackson-dataformat-cbor
%doc cbor/README.md cbor/release-notes/*
%doc LICENSE

%files -n jackson-dataformat-smile -f .mfiles-jackson-dataformat-smile
%doc smile/README.md smile/release-notes/*
%doc LICENSE

%changelog
* Wed Dec 02 2026 Evgeniy Serov <scala@altlinux.org> 2.23.0-alt1
- Updated to 2.23.0.
- Switched build dependencies to Maven coordinates.
- Enabled new Ion module.

* Tue Aug 11 2026 Evgeniy Serov <scala@altlinux.org> 2.22.1-alt1
- Automatically updated to 2.22.1.
- Enabled javadoc.

* Thu Apr 02 2026 Anton Meleshnikov <alton@altlinux.org> 2.20.1-alt2
- FTBFS fix.

* Mon Nov 10 2025 Ivan Khanas <xeno@altlinux.org> 2.20.1-alt1
- New version.

* Mon Jun 13 2022 Igor Vlasenko <viy@altlinux.org> 2.9.8-alt1_9jpp11
- java11 build

* Wed Jan 29 2020 Igor Vlasenko <viy@altlinux.ru> 2.9.8-alt1_3jpp8
- fc update

* Sat Jul 13 2019 Igor Vlasenko <viy@altlinux.ru> 2.9.8-alt1_1jpp8
- new version

* Tue Feb 05 2019 Igor Vlasenko <viy@altlinux.ru> 2.9.4-alt1_4jpp8
- fc29 update

* Fri May 18 2018 Igor Vlasenko <viy@altlinux.ru> 2.9.4-alt1_3jpp8
- new version

