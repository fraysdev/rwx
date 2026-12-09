import QtQuick
import QtQuick.Controls

StatusLabel {
    id: root

    signal clicked()

    TapHandler {
        onTapped: root.clicked()
    }

    HoverHandler {
        cursorShape: Qt.PointingHandCursor
    }
}
