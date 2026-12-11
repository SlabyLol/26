#!/usr/bin/env python3
"""Dense 3-column Linux/Debian command cheat sheet (approx. 2 pages, A4)."""

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, black, white

# ---------- Content (German descriptions) ----------
SECTIONS = [
    ("Dateien & Verzeichnisse", [
        ("ls -la", "ausführliche Liste inkl. versteckt"),
        ("ls -lh", "lesbare Größen"),
        ("ls -lt", "nach Zeit sortiert"),
        ("cd /pfad", "Verzeichnis wechseln"),
        ("cd ~", "ins Home-Verzeichnis"),
        ("cd -", "zum vorherigen Verzeichnis"),
        ("pwd", "aktuelles Verzeichnis anzeigen"),
        ("mkdir -p a/b/c", "Verzeichnisse rekursiv anlegen"),
        ("rmdir ordner", "leeres Verzeichnis löschen"),
        ("rm -rf ordner", "rekursiv + erzwungen löschen"),
        ("rm -i datei", "mit Nachfrage löschen"),
        ("cp -r quelle ziel", "rekursiv kopieren"),
        ("cp -a quelle ziel", "Archive-Modus (Rechte+Zeit)"),
        ("mv alt neu", "umbenennen / verschieben"),
        ("ln -s ziel link", "symbolischen Link erstellen"),
        ("ln datei hardlink", "Hardlink erstellen"),
        ("cat datei", "Inhalt ausgeben"),
        ("less datei", "Seite für Seite lesen"),
        ("more datei", "einfacher Pager"),
        ("head -n 20 datei", "erste 20 Zeilen"),
        ("tail -n 20 datei", "letzte 20 Zeilen"),
        ("tail -f datei", "live mitlesen (Log)"),
        ("wc -l datei", "Zeilen zählen"),
        ("file datei", "Dateityp erkennen"),
        ("stat datei", "detaillierte Datei-Infos"),
        ("touch datei", "leere Datei / Zeitstempel"),
        ("find . -name '*.txt'", "Dateien suchen"),
        ("find . -type f -size +10M", "große Dateien finden"),
        ("find . -mtime -7", "in letzten 7 Tagen geändert"),
        ("locate datei", "schnell suchen (updatedb)"),
        ("which befehl", "Pfad eines Befehls"),
        ("whereis befehl", "Binary + Manpage finden"),
        ("tree -L 2", "Verzeichnisbaum"),
        ("du -sh *", "Größe der Inhalte"),
        ("du -h --max-depth=1", "Größe pro Unterordner"),
        ("df -h", "Festplattenbelegung"),
        ("df -i", "Inodes anzeigen"),
        ("mount", "eingehängte Dateisysteme"),
        ("lsblk", "Blockgeräte anzeigen"),
        ("blkid", "UUID / Labels anzeigen"),
    ]),
    ("Berechtigungen & Eigentümer", [
        ("chmod 755 datei", "Rechte setzen (rwxr-xr-x)"),
        ("chmod u+x datei", "Ausführbar für Owner"),
        ("chmod -R 644 ordner", "rekursiv Rechte setzen"),
        ("chown user:group datei", "Eigentümer ändern"),
        ("chown -R user ordner", "rekursiv Eigentümer"),
        ("chgrp gruppe datei", "Gruppe ändern"),
        ("umask", "aktuelle Umask anzeigen"),
        ("umask 022", "Umask setzen"),
        ("getfacl datei", "ACL anzeigen"),
        ("setfacl -m u:user:rwx datei", "ACL setzen"),
        ("lsattr datei", "erweiterte Attribute"),
        ("chattr +i datei", "immutable machen"),
        ("sudo -i", "Root-Shell"),
        ("sudo -u user befehl", "als anderer User"),
        ("su - user", "User wechseln"),
        ("passwd", "eigenes Passwort ändern"),
        ("passwd user", "Passwort eines Users ändern"),
    ]),
    ("Paketverwaltung (Debian/Ubuntu)", [
        ("apt update", "Paketlisten aktualisieren"),
        ("apt upgrade", "Pakete aktualisieren"),
        ("apt full-upgrade", "mit Abhängigkeitsauflösung"),
        ("apt install paket", "Paket installieren"),
        ("apt install -y paket", "ohne Nachfrage"),
        ("apt remove paket", "Paket entfernen"),
        ("apt purge paket", "inkl. Konfigurationsdateien"),
        ("apt autoremove", "verwaiste Abhängigkeiten"),
        ("apt search stichwort", "Paket suchen"),
        ("apt show paket", "Paketdetails anzeigen"),
        ("apt list --installed", "installierte Pakete"),
        ("apt list --upgradable", "aktualisierbare Pakete"),
        ("apt clean", "Cache leeren"),
        ("apt autoclean", "alte Pakete aus Cache"),
        ("dpkg -i paket.deb", "lokales .deb installieren"),
        ("dpkg -l", "alle installierten Pakete"),
        ("dpkg -L paket", "Dateien eines Pakets"),
        ("dpkg -S datei", "welches Paket besitzt Datei"),
        ("dpkg-reconfigure paket", "Paket neu konfigurieren"),
        ("apt-cache policy paket", "Versions- & Quelleninfo"),
        ("apt-mark hold paket", "Paket auf Hold setzen"),
        ("apt-mark unhold paket", "Hold aufheben"),
        ("apt edit-sources", "sources.list bearbeiten"),
        ("add-apt-repository ppa:...", "PPA hinzufügen"),
        ("aptitude", "interaktiver Paketmanager"),
    ]),
    ("Systeminfo & Hardware", [
        ("uname -a", "Kernel & Architektur"),
        ("hostnamectl", "Hostname & OS-Info"),
        ("cat /etc/os-release", "Distributions-Info"),
        ("lsb_release -a", "LSB Release Info"),
        ("uptime", "Laufzeit & Load"),
        ("free -h", "Arbeitsspeicher"),
        ("cat /proc/cpuinfo", "CPU-Details"),
        ("lscpu", "CPU übersichtlich"),
        ("lshw -short", "Hardware-Übersicht"),
        ("lspci", "PCI-Geräte"),
        ("lsusb", "USB-Geräte"),
        ("dmesg | tail", "Kernel-Meldungen"),
        ("journalctl -xe", "Systemd-Journal"),
        ("journalctl -u service", "Logs eines Dienstes"),
        ("journalctl -b", "Logs seit Boot"),
        ("timedatectl", "Zeit & Zeitzone"),
        ("timedatectl set-timezone Europe/Berlin", "Zeitzone setzen"),
        ("hwclock", "Hardware-Uhr"),
        ("sensors", "Temperatursensoren (lm-sensors)"),
        ("inxi -Fxxxz", "ausführliche Systeminfo"),
    ]),
    ("Prozesse & Performance", [
        ("ps aux", "alle Prozesse"),
        ("ps -ef", "alle Prozesse (alternativ)"),
        ("ps aux | grep name", "Prozess suchen"),
        ("top", "interaktive Prozessliste"),
        ("htop", "bessere interaktive Ansicht"),
        ("pgrep -a name", "PIDs mit Kommandozeile"),
        ("pkill name", "Prozess nach Name beenden"),
        ("kill PID", "Prozess beenden (SIGTERM)"),
        ("kill -9 PID", "Prozess erzwingen (SIGKILL)"),
        ("killall name", "alle Prozesse mit Name"),
        ("nice -n 10 befehl", "mit niedriger Priorität starten"),
        ("renice -n 5 PID", "Priorität ändern"),
        ("nohup befehl &", "im Hintergrund, überlebt Logout"),
        ("jobs", "Hintergrundjobs der Shell"),
        ("bg %1", "Job fortsetzen im Hintergrund"),
        ("fg %1", "Job in Vordergrund holen"),
        ("ctrl+z", "Job anhalten"),
        ("screen", "Terminal-Multiplexer"),
        ("tmux", "moderner Multiplexer"),
        ("strace -p PID", "Systemcalls eines Prozesses"),
        ("lsof -i", "offene Netzwerkverbindungen"),
        ("lsof -p PID", "Dateien eines Prozesses"),
        ("fuser -v datei", "Prozesse die Datei nutzen"),
        ("iotop", "I/O nach Prozess"),
        ("vmstat 1", "virtuelle Speicherstatistik"),
        ("iostat -x 1", "Disk-I/O Statistik"),
    ]),
    ("Netzwerk", [
        ("ip a", "IP-Adressen anzeigen"),
        ("ip addr show", "IP-Adressen (ausführlich)"),
        ("ip link", "Netzwerkschnittstellen"),
        ("ip route", "Routing-Tabelle"),
        ("ip r", "kurze Routing-Tabelle"),
        ("ss -tulpn", "offene Ports & Prozesse"),
        ("ss -s", "Socket-Statistik"),
        ("netstat -tulpn", "klassisch (net-tools)"),
        ("ping host", "Erreichbarkeit prüfen"),
        ("ping -c 4 host", "4 Pakete senden"),
        ("traceroute host", "Route anzeigen"),
        ("mtr host", "interaktives traceroute"),
        ("dig domain", "DNS-Abfrage"),
        ("nslookup domain", "DNS-Abfrage (alt)"),
        ("host domain", "einfache DNS-Abfrage"),
        ("curl -I url", "HTTP-Header abrufen"),
        ("curl -O url", "Datei herunterladen"),
        ("wget url", "Datei herunterladen"),
        ("wget -c url", "Download fortsetzen"),
        ("scp datei user@host:/pfad", "Datei per SSH kopieren"),
        ("scp -r ordner user@host:/pfad", "Ordner per SSH"),
        ("rsync -avz quelle ziel", "effizient synchronisieren"),
        ("rsync -avz --delete q z", "mit Löschen von Überschuss"),
        ("ssh user@host", "SSH-Verbindung"),
        ("ssh -p 2222 user@host", "anderer Port"),
        ("ssh-keygen -t ed25519", "SSH-Key erzeugen"),
        ("ssh-copy-id user@host", "Key auf Server kopieren"),
        ("nmap -sV host", "Portscan + Versionen"),
        ("nmap -p 1-1000 host", "Portbereich scannen"),
        ("tcpdump -i eth0", "Pakete mitschneiden"),
        ("iftop", "Bandbreitennutzung live"),
        ("nethogs", "Bandbreite pro Prozess"),
        ("nmcli device status", "NetworkManager Status"),
        ("nmcli connection show", "Verbindungen anzeigen"),
    ]),
    ("Text & Suche", [
        ("grep muster datei", "Zeilen mit Muster finden"),
        ("grep -r muster ordner", "rekursiv suchen"),
        ("grep -i muster datei", "groß/klein egal"),
        ("grep -n muster datei", "mit Zeilennummern"),
        ("grep -v muster datei", "Zeilen ohne Muster"),
        ("grep -E 'a|b' datei", "erweiterte Regex"),
        ("egrep 'a|b' datei", "wie grep -E"),
        ("fgrep text datei", "feste Zeichenkette"),
        ("sed 's/alt/neu/g' datei", "ersetzen"),
        ("sed -i 's/alt/neu/g' datei", "direkt in Datei"),
        ("awk '{print $1}' datei", "Spalte ausgeben"),
        ("awk -F: '{print $1}' /etc/passwd", "mit Trennzeichen"),
        ("cut -d: -f1 /etc/passwd", "Spalte ausschneiden"),
        ("sort datei", "sortieren"),
        ("sort -n datei", "numerisch sortieren"),
        ("sort -u datei", "unique sortieren"),
        ("uniq datei", "doppelte entfernen"),
        ("uniq -c datei", "zählen"),
        ("tr 'a-z' 'A-Z'", "Zeichen ersetzen"),
        ("diff datei1 datei2", "Unterschiede anzeigen"),
        ("diff -u datei1 datei2", "unified Diff"),
        ("vimdiff datei1 datei2", "Diff im Editor"),
        ("wc datei", "Zeilen, Wörter, Zeichen"),
        ("xargs befehl", "Argumente aus Stdin"),
        ("tee datei", "Ausgabe speichern + anzeigen"),
        ("column -t datei", "spaltenweise formatieren"),
    ]),
    ("Komprimierung & Archive", [
        ("tar -czf archiv.tar.gz ordner", "gzip-tar erstellen"),
        ("tar -xzf archiv.tar.gz", "gzip-tar entpacken"),
        ("tar -cjf archiv.tar.bz2 ordner", "bzip2-tar"),
        ("tar -xjf archiv.tar.bz2", "bzip2 entpacken"),
        ("tar -cJf archiv.tar.xz ordner", "xz-tar"),
        ("tar -xJf archiv.tar.xz", "xz entpacken"),
        ("tar -tf archiv.tar.gz", "Inhalt auflisten"),
        ("gzip datei", "gzip komprimieren"),
        ("gunzip datei.gz", "gzip entpacken"),
        ("bzip2 datei", "bzip2 komprimieren"),
        ("bunzip2 datei.bz2", "bzip2 entpacken"),
        ("xz datei", "xz komprimieren"),
        ("unxz datei.xz", "xz entpacken"),
        ("zip -r archiv.zip ordner", "ZIP erstellen"),
        ("unzip archiv.zip", "ZIP entpacken"),
        ("unzip -l archiv.zip", "ZIP-Inhalt"),
        ("7z a archiv.7z ordner", "7z erstellen"),
        ("7z x archiv.7z", "7z entpacken"),
    ]),
    ("Benutzer & Gruppen", [
        ("whoami", "aktueller User"),
        ("id", "UID, GID, Gruppen"),
        ("id user", "Infos zu User"),
        ("who", "angemeldete User"),
        ("w", "angemeldete User + was sie tun"),
        ("last", "letzte Logins"),
        ("lastb", "fehlgeschlagene Logins"),
        ("useradd -m user", "User anlegen + Home"),
        ("useradd -m -s /bin/bash user", "mit Bash"),
        ("usermod -aG gruppe user", "zu Gruppe hinzufügen"),
        ("usermod -L user", "Account sperren"),
        ("usermod -U user", "Account entsperren"),
        ("userdel -r user", "User + Home löschen"),
        ("groupadd gruppe", "Gruppe anlegen"),
        ("groupdel gruppe", "Gruppe löschen"),
        ("groups", "eigene Gruppen"),
        ("getent passwd", "alle User anzeigen"),
        ("getent group", "alle Gruppen"),
        ("passwd -S user", "Passwort-Status"),
        ("chage -l user", "Passwort-Ablaufinfo"),
    ]),
    ("Dienste (systemd)", [
        ("systemctl status dienst", "Status anzeigen"),
        ("systemctl start dienst", "Dienst starten"),
        ("systemctl stop dienst", "Dienst stoppen"),
        ("systemctl restart dienst", "Dienst neu starten"),
        ("systemctl reload dienst", "Konfig neu laden"),
        ("systemctl enable dienst", "autostart aktivieren"),
        ("systemctl disable dienst", "autostart deaktivieren"),
        ("systemctl is-enabled dienst", "Autostart prüfen"),
        ("systemctl is-active dienst", "läuft der Dienst?"),
        ("systemctl list-units --type=service", "alle Services"),
        ("systemctl list-unit-files", "Unit-Dateien"),
        ("systemctl daemon-reload", "Unit-Dateien neu laden"),
        ("systemctl mask dienst", "Dienst komplett blockieren"),
        ("systemctl unmask dienst", "Blockade aufheben"),
        ("journalctl -u dienst -f", "Logs live folgen"),
        ("journalctl --since today", "Logs von heute"),
        ("journalctl -p err", "nur Fehler"),
        ("systemctl poweroff", "herunterfahren"),
        ("systemctl reboot", "neu starten"),
        ("systemctl suspend", "Ruhezustand"),
        ("systemctl hibernate", "Hibernate"),
    ]),
    ("Festplatten & Partitionen", [
        ("lsblk -f", "Geräte + Dateisysteme"),
        ("fdisk -l", "Partitionstabellen"),
        ("parted -l", "Partitionen (parted)"),
        ("mkfs.ext4 /dev/sdX1", "ext4 formatieren"),
        ("mkfs.xfs /dev/sdX1", "xfs formatieren"),
        ("mkfs.btrfs /dev/sdX1", "btrfs formatieren"),
        ("mount /dev/sdX1 /mnt", "einhängen"),
        ("umount /mnt", "aushängen"),
        ("umount -l /mnt", "lazy unmount"),
        ("mount -o remount,rw /", "Root rw remounten"),
        ("swapon -s", "Swap anzeigen"),
        ("swapon /dev/sdX2", "Swap aktivieren"),
        ("swapoff /dev/sdX2", "Swap deaktivieren"),
        ("mkswap /dev/sdX2", "Swap-Partition vorbereiten"),
        ("blkid /dev/sdX1", "UUID einer Partition"),
        ("e2fsck -f /dev/sdX1", "ext-Dateisystem prüfen"),
        ("resize2fs /dev/sdX1", "ext-FS vergrößern"),
        ("xfs_growfs /mnt", "xfs vergrößern"),
        ("btrfs filesystem show", "btrfs Infos"),
        ("smartctl -a /dev/sda", "SMART-Status (smartmontools)"),
    ]),
    ("Shell & Diverses", [
        ("history", "Befehlshistorie"),
        ("!!", "letzten Befehl wiederholen"),
        ("!n", "Befehl Nr. n aus History"),
        ("!$", "letztes Argument des letzten Befehls"),
        ("alias ll='ls -la'", "Alias anlegen"),
        ("unalias ll", "Alias entfernen"),
        ("export VAR=wert", "Umgebungsvariable setzen"),
        ("echo $VAR", "Variable ausgeben"),
        ("env", "alle Umgebungsvariablen"),
        ("printenv VAR", "eine Variable"),
        ("source datei", "Skript in aktueller Shell"),
        (". datei", "wie source"),
        ("date", "Datum und Uhrzeit"),
        ("date +%Y-%m-%d", "formatiertes Datum"),
        ("cal", "Kalender"),
        ("bc", "Taschenrechner"),
        ("seq 1 10", "Zahlenfolge"),
        ("yes text", "endlos text ausgeben"),
        ("clear", "Terminal leeren"),
        ("reset", "Terminal zurücksetzen"),
        ("watch -n 1 befehl", "Befehl alle 1s wiederholen"),
        ("time befehl", "Laufzeit messen"),
        ("timeout 10s befehl", "nach 10s abbrechen"),
        ("man befehl", "Manpage anzeigen"),
        ("man -k stichwort", "Manpages durchsuchen"),
        ("info befehl", "Info-Dokumentation"),
        ("help eingebaut", "Hilfe zu Shell-Builtin"),
        ("type befehl", "Art des Befehls"),
        ("command -v befehl", "Pfad oder Typ"),
        ("hash -r", "Befehlscache leeren"),
        ("ulimit -a", "Ressourcenlimits"),
        ("crontab -e", "eigene Crontab bearbeiten"),
        ("crontab -l", "eigene Crontab anzeigen"),
        ("at jetzt + 5 minuten", "einmaligen Job planen"),
        ("batch", "Job bei niedriger Last"),
        ("logger \"Nachricht\"", "in Syslog schreiben"),
        ("dmesg -T", "Kernel-Log mit Zeitstempel"),
        ("sync", "Caches auf Platte schreiben"),
        ("shutdown -h now", "sofort herunterfahren"),
        ("shutdown -r +10", "in 10 Min. neu starten"),
        ("reboot", "neu starten"),
        ("poweroff", "ausschalten"),
        ("halt", "System anhalten"),
    ]),
]


def main():
    output = "/home/workdir/artifacts/linux_debian_befehle.pdf"
    page_w, page_h = A4
    c = canvas.Canvas(output, pagesize=A4)

    header_bg = HexColor("#1a365d")
    section_bg = HexColor("#2b6cb0")
    cmd_color = HexColor("#1a202c")
    desc_color = HexColor("#4a5568")
    line_color = HexColor("#cbd5e0")

    margin = 6 * mm
    col_gap = 3.5 * mm
    usable_w = page_w - 2 * margin
    col_w = (usable_w - 2 * col_gap) / 3
    top_after_header = page_h - 16 * mm
    bottom_y = 8 * mm

    # Flatten items
    items = []
    for title, cmds in SECTIONS:
        items.append(("section", title))
        for cmd, desc in cmds:
            items.append(("cmd", cmd, desc))

    font_cmd = "Courier-Bold"
    font_desc = "Helvetica"
    size_cmd = 6.0
    size_desc = 5.8
    leading = 7.3
    section_h = 8.5

    col = 0
    y = top_after_header
    page = 1
    item_index = 0
    # Force roughly half the content onto page 2 for balanced 2-page layout
    mid_point = len(items) // 2

    def draw_header():
        c.setFillColor(header_bg)
        c.rect(0, page_h - 12 * mm, page_w, 12 * mm, fill=1, stroke=0)
        c.setFillColor(white)
        c.setFont("Helvetica-Bold", 10)
        c.drawCentredString(page_w / 2, page_h - 7.5 * mm, "Linux / Debian – Befehlszettel")
        c.setFont("Helvetica", 6.5)
        c.drawCentredString(page_w / 2, page_h - 10.5 * mm, "Häufige & nützliche Kommandos  ·  dreispaltig  ·  zum Ausdrucken")

    def draw_footer():
        c.setFont("Helvetica", 6.5)
        c.setFillColor(HexColor("#718096"))
        c.drawCentredString(page_w / 2, 3.5 * mm, f"Linux / Debian Befehlszettel  ·  Seite {page}")

    def col_x():
        return margin + col * (col_w + col_gap)

    def new_column_or_page(force_page=False):
        nonlocal col, y, page
        col += 1
        if col >= 3 or force_page:
            draw_footer()
            c.showPage()
            page += 1
            col = 0
            draw_header()
            for i in range(1, 3):
                x = margin + i * (col_w + col_gap) - col_gap / 2
                c.setStrokeColor(line_color)
                c.setLineWidth(0.3)
                c.line(x, bottom_y + 2, x, top_after_header - 2)
            y = top_after_header
        else:
            y = top_after_header

    # First page header + guides
    draw_header()
    for i in range(1, 3):
        x = margin + i * (col_w + col_gap) - col_gap / 2
        c.setStrokeColor(line_color)
        c.setLineWidth(0.3)
        c.line(x, bottom_y + 2, x, top_after_header - 2)

    for item in items:
        item_index += 1
        # After roughly half the items, force a new page once
        if item_index == mid_point + 1 and page == 1:
            # finish current column flow then force page
            while col < 2:
                new_column_or_page()
            new_column_or_page(force_page=True)

        if item[0] == "section":
            needed = section_h + 1
        else:
            needed = leading

        if y - needed < bottom_y:
            new_column_or_page()

        x = col_x()

        if item[0] == "section":
            c.setFillColor(section_bg)
            c.roundRect(x, y - 6.8, col_w - 0.5, 8, 1.2, fill=1, stroke=0)
            c.setFillColor(white)
            c.setFont("Helvetica-Bold", 6.5)
            c.drawString(x + 1.8, y - 5.0, item[1])
            y -= section_h
        else:
            cmd, desc = item[1], item[2]
            c.setFillColor(cmd_color)
            c.setFont(font_cmd, size_cmd)
            c.drawString(x, y, cmd)
            cmd_w = c.stringWidth(cmd + "  ", font_cmd, size_cmd)
            remaining = col_w - cmd_w - 1.5
            c.setFillColor(desc_color)
            c.setFont(font_desc, size_desc)
            if remaining > 28 and c.stringWidth(desc, font_desc, size_desc) <= remaining:
                c.drawString(x + cmd_w, y, desc)
            else:
                y -= leading * 0.92
                words = desc.split()
                line = ""
                for w in words:
                    test = (line + " " + w).strip()
                    if c.stringWidth(test, font_desc, size_desc) <= col_w - 2:
                        line = test
                    else:
                        if line:
                            c.drawString(x + 1, y, line)
                            y -= leading * 0.9
                        line = w
                if line:
                    c.drawString(x + 1, y, line)
            y -= leading

    draw_footer()
    c.save()
    print(f"Created: {output}")
    print(f"Pages: {page}")


if __name__ == "__main__":
    main()
