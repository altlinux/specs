Name:           rabbitmq-java-client
Version:        5.18.0
Release:        alt1

Summary:        RabbitMQ Java client
License:        Apache-2.0 OR GPL-2.0-only OR MPL-2.0
Group:          Development/Java
URL:            https://www.rabbitmq.com/client-libraries/java-client
VCS:            https://github.com/rabbitmq/rabbitmq-java-client

Source0:        %name-%version.tar
Source1:        rabbitmq-codegen-20201116.tar

BuildRequires(pre):  rpm-macros-java
BuildRequires:  jpackage-default
BuildRequires:  maven-local
BuildRequires:  python3

BuildRequires:  mvn(org.codehaus.mojo:build-helper-maven-plugin)
BuildRequires:  mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires:  mvn(com.fasterxml.jackson.core:jackson-databind)

BuildArch:      noarch

%description
The RabbitMQ Java client library allows Java and JVM-based applications to
connect to and interact with RabbitMQ nodes using AMQP 0.9.1.

%javadoc_package

%prep
%setup -a1

%pom_xpath_remove pom:build/pom:extensions

%pom_remove_plugin :maven-source-plugin
%pom_remove_plugin :maven-failsafe-plugin
%pom_remove_plugin :groovy-maven-plugin
%pom_remove_plugin :keytool-maven-plugin

%pom_remove_dep :junit-bom

%pom_remove_dep io.dropwizard.metrics:metrics-core
rm -f src/main/java/com/rabbitmq/client/impl/StandardMetricsCollector.java

%pom_remove_dep io.micrometer:micrometer-core
rm src/main/java/com/rabbitmq/client/impl/MicrometerMetricsCollector.java

%pom_remove_dep io.opentelemetry:opentelemetry-api
rm -f src/main/java/com/rabbitmq/client/impl/OpenTelemetryMetricsCollector.java

%build
export PYTHONPATH="$PWD/rabbitmq-codegen-20201116"
python3 ./codegen.py header "$PYTHONPATH/amqp-rabbitmq-0.9.1.json" src/main/java/com/rabbitmq/client/AMQP.java
python3 ./codegen.py body "$PYTHONPATH/amqp-rabbitmq-0.9.1.json" src/main/java/com/rabbitmq/client/impl/AMQImpl.java
%mvn_build -f

%install
%mvn_install

%files -f .mfiles
%doc LICENSE LICENSE-APACHE2 LICENSE-GPL2 LICENSE-MPL-RabbitMQ README.md

%changelog
* Wed Dec 09 2026 Evgeniy Serov <scala@altlinux.org> 5.18.0-alt1
- Updated to 5.18.0.
- Returned to Sisyphus.

* Sat Jul 13 2019 Igor Vlasenko <viy@altlinux.ru> 3.6.5-alt1_7jpp8
- explicit build with java8

* Mon Jun 17 2019 Igor Vlasenko <viy@altlinux.ru> 3.6.5-alt1_6jpp8
- fc29 update

* Tue Apr 24 2018 Igor Vlasenko <viy@altlinux.ru> 3.6.5-alt1_4jpp8
- fixes for e2k

* Sat Nov 04 2017 Igor Vlasenko <viy@altlinux.ru> 3.6.5-alt1_1jpp8
- new version

* Fri Nov 25 2016 Igor Vlasenko <viy@altlinux.ru> 3.6.0-alt1_2jpp8
- new version

* Tue Feb 09 2016 Igor Vlasenko <viy@altlinux.ru> 3.5.5-alt1_1jpp8
- java 8 mass update

