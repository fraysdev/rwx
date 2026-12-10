pragma ComponentBehavior: Bound

import QtQuick
import QtQuick.Controls

Row {
    id: root
    required property string offset
    required property var hexBytes
    required property var asciiBytes

    property int hoverIndex: -1

    spacing: 16

    Label {
        width: fm.advanceWidth("00000000") + 8
        text: root.offset
        font: fm.font
        horizontalAlignment: Text.AlignHCenter
        verticalAlignment: Text.AlignVCenter

        background: Rectangle {
            color: "transparent"
            radius: 4

            Rectangle {
                anchors.fill: parent
                color: "white"
                radius: 4
                opacity: root.hoverIndex !== -1 ? 0.2 : 0
                Behavior on opacity { NumberAnimation { duration: 100 } }
            }
        }
    }

    Row {
        spacing: 8

        Repeater {
            model: 4

            Row {
                id: group
                required property int index
                spacing: 0

                Repeater {
                    model: 4

                    Label {
                        id: hexLabel
                        required property int index
                        readonly property int byteIndex: group.index * 4 + index

                        width: fm.advanceWidth("00") + 8
                        text: byteIndex < root.hexBytes.length ? root.hexBytes[byteIndex] : ""
                        font: fm.font
                        horizontalAlignment: Text.AlignHCenter
                        verticalAlignment: Text.AlignVCenter

                        background: Rectangle {
                            color: "transparent"
                            radius: 4

                            Rectangle {
                                anchors.fill: parent
                                color: "white"
                                radius: 4
                                opacity: root.hoverIndex === hexLabel.byteIndex ? 0.2 : 0
                                Behavior on opacity { NumberAnimation { duration: 100 } }
                            }
                        }

                        HoverHandler {
                            onHoveredChanged: root.hoverIndex = hovered ? hexLabel.byteIndex : root.hoverIndex
                        }
                    }

                }
            }
        }
    }

    Row {
        spacing: 0

        Repeater {
            model: 16

            Label {
                id: asciiLabel
                required property int index

                width: fm.advanceWidth("0") + 8
                text: index < root.asciiBytes.length ? root.asciiBytes[index] : ""
                font: fm.font
                horizontalAlignment: Text.AlignHCenter
                verticalAlignment: Text.AlignVCenter

                background: Rectangle {
                    color: "transparent"
                    radius: 4

                    Rectangle {
                        anchors.fill: parent
                        color: "white"
                        radius: 4
                        opacity: root.hoverIndex === asciiLabel.index ? 0.2 : 0
                        Behavior on opacity { NumberAnimation { duration: 100 } }
                    }
                }

                HoverHandler {
                    onHoveredChanged: root.hoverIndex = hovered ? asciiLabel.index : root.hoverIndex
                }
            }
        }
    }


    FontMetrics {
        id: fm
        font.family: "monospace"
        font.pointSize: 10
    }

    HoverHandler {
        onHoveredChanged: root.hoverIndex = hovered ? root.hoverIndex : -1
    }
}