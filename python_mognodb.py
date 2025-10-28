
import db_ops  # importing our new modular MongoDB functions

def main():
    while True:
        print("\nYouTube Manager App")
        print("1. List all videos")
        print("2. Add new video")
        print("3. Update a video")
        print("4. Delete a video")
        print("5. Exit the app")

        choice = input("Enter your choice: ")

        if choice == '1':
            videos = db_ops.list_videos()   
            print("\nAll Videos:")
            for video in videos:
                print(f"ID={video['_id']}, Name: {video['name']}, Time: {video['time']}")

        elif choice == '2':
            name = input("Enter the video name: ")
            time = input("Enter the video time: ")
            msg = db_ops.add_video(name, time)
            print(msg)

        elif choice == '3':
            video_id = input("Enter the video ID to update: ")
            new_name = input("Enter the new video name: ")
            new_time = input("Enter the new video time: ")
            msg = db_ops.update_video(video_id, new_name, new_time)
            print(msg)

        elif choice == '4':
            video_id = input("Enter the video ID to delete: ")
            msg = db_ops.delete_video(video_id)
            print(msg)

        elif choice == '5':
            print("Exiting the app...")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()

