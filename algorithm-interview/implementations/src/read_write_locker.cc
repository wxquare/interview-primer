#include <condition_variable>
#include <mutex>

using namespace std;

class ReadWriteLock {
  private:
    mutex mtx;
    condition_variable cv1; // block by a writer
    condition_variable cv2; // block by a reader
    int waiteForWrite;
    int waiteForRead;
    int reading;
    enum { RLOCK, WLOCK, NOLOCK };
    int state;

  public:
    // first write.
    void rLock() {
        unique_lock<mutex> lck(mtx);
        while (state == WLOCK || waiteForWrite != 0) {
            waiteForRead++;
            cv1.wait(lck);
        }
        reading++;
        state = RLOCK;
    }

    void rUnlock() {
        unique_lock<mutex> lck(mtx);
        reading--;
        if (reading == 0) {
            state = NOLOCK;
            cv2.notify_all();
        }
    }

    // request write lock
    void wLock() {
        unique_lock<mutex> lck(mtx);
        while (state == RLOCK || state == WLOCK) {
            waiteForWrite++;
            cv2.wait(lck);
        }
        state = WLOCK;
    }

    void wUnlock() {
        unique_lock<mutex> lck(mtx);
        state = NOLOCK;
        cv1.notify_all();
    }
};