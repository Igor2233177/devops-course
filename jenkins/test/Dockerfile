FROM ubuntu:24.04

WORKDIR /app

COPY count_files.sh /app/count_files.sh
COPY deb/DEBIAN/control /app/deb/DEBIAN/control

RUN mkdir -p /app/deb/usr/bin && \
    install -m 755 /app/count_files.sh /app/deb/usr/bin/count-files && \
    dpkg-deb --build --root-owner-group /app/deb /app/count-files.deb && \
    apt-get update && \
    apt-get install -y /app/count-files.deb && \
    rm -rf /var/lib/apt/lists/*

CMD ["/usr/bin/count-files"]
