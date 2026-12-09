import QtQuick
import QtQuick.Controls

Label {
    id: root

    property color backgroundColor: "transparent"

    color: "white"
    font.family: "JetbrainsMono NF"
    leftPadding: 8
    rightPadding: 8
    horizontalAlignment: Text.AlignHCenter
    verticalAlignment: Text.AlignVCenter

    background: Rectangle {
        color: root.backgroundColor

        Rectangle {
            anchors.fill: parent
            color: "white"
            opacity: hover.hovered ? 0.05 : 0
            Behavior on opacity { NumberAnimation { duration: 100 } }
        }
    }

    HoverHandler { id: hover }
}
