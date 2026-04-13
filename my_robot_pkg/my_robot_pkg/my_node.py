#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from std_msgs.msg import String
import requests


class MyNode(Node):

    def __init__(self):
        super().__init__('my_node')
        self.publisher_ = self.create_publisher(String, 'my_topic', 10)
        self.timer = self.create_timer(1.0, self.publish_message)
        self.count = 0

    def publish_message(self):
        msg = String()
        msg.data = f"My Message {self.count}"
        self.publisher_.publish(msg)
        self.get_logger().info(f"Publishing: {msg.data}")

        # ------------------ SEND TO BACKEND ------------------
        try:
            response = requests.post(
                "http://localhost:8000/robot-data",
                json={"message": msg.data},
                timeout=2
            )
            self.get_logger().info(f"Backend response: {response.text}")
        except Exception as e:
            self.get_logger().error(f"Error sending data: {e}")

        # ------------------ GET COMMAND FROM BACKEND ------------------
        try:
            response = requests.get("http://localhost:8000/command", timeout=2)

            # Safe response handling
            if response.status_code == 200:
                try:
                    cmd = response.json()
                except Exception:
                    self.get_logger().warn("Invalid JSON from backend")
                    cmd = {}
            else:
                self.get_logger().warn(f"Bad response: {response.status_code}")
                cmd = {}

            self.get_logger().info(f"Command received: {cmd}")

            # ------------------ SAFE COMMAND EXTRACTION ------------------
            action = "none"

            if isinstance(cmd, dict):
                command = cmd.get("command")

                if isinstance(command, dict):
                    # Handle nested structure safely
                    if isinstance(command.get("command"), dict):
                        nested = command.get("command")
                        action = nested.get("action", "none")
                    else:
                        action = command.get("action", "none")

            self.get_logger().info(f"Final action: {action}")

            # ------------------ ACTION HANDLING ------------------
            if action == "move_forward":
                self.get_logger().info("🚀 Moving Forward")
            elif action == "stop":
                self.get_logger().info("🛑 Stopped")
            else:
                self.get_logger().info(f"Unknown action: {action}")

        except Exception as e:
            self.get_logger().error(f"Command Error: {e}")

        self.count += 1


def main(args=None):
    rclpy.init(args=args)
    node = MyNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()