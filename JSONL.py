###################################################################################################
# Imports
###################################################################################################

# Std
import json
import os


###################################################################################################
# JSONL
###################################################################################################

class JSONL():

    # Ctor ####################################################################

    def __init__(self, path):
        self._path = path
        self._f = None


    # Public API ##############################################################
    
    def open(self, mode="r"):
        if self._f is None:
            try:
                os.makedirs(os.path.dirname(self._path), exist_ok=True)
                self._f = open(self._path, mode, encoding='utf-8')
            except Exception as e:
                raise RuntimeError(f"Failed to open file {self._path} with mode {mode}: {e}")       
    #--------------------------------------------------------------------------
    
    def add(self, obj):
        try:
            line = json.dumps(obj)
            self.add_raw(line)
        except Exception as e:
            raise ValueError(f"Failed to serialize object to JSON: {e}")

        
    #--------------------------------------------------------------------------

    def add_raw(self, line):       
        if not isinstance(line, str):
            raise ValueError("Line must be a string")
                
        try:
            self._f.write(line + '\n')
            self._f.flush()
        except IOError as e:
            raise RuntimeError(f"Failed to write line to file {self._path}: {e}")

    #--------------------------------------------------------------------------

    def read_objects(self, ignore_bad_lines=True):
        if self._f:
            self._f.flush()
        
        try:
            with open(self._path, 'r', encoding='utf-8') as f:
                for line_num, line in enumerate(f, 1):
                    line = line.strip()
                    if not line:
                        continue
                    try:
                        yield json.loads(line)
                    except json.JSONDecodeError as e:
                        if ignore_bad_lines:
                            continue
                        else:
                            raise ValueError(f"Failed to parse JSON on line {line_num} in file {self._path}: {e}")
        except FileNotFoundError:
            raise RuntimeError(f"File not found: {self._path}")
        except Exception as e:
            raise RuntimeError(f"Failed to read objects from file {self._path}: {e}")

    #--------------------------------------------------------------------------

    def close(self):        
        if self._f:
            try:
                self._f.flush()
                self._f.close()
                self._f = None
            except Exception as e:
                raise RuntimeError(f"Failed to close file {self._path}: {e}")


###################################################################################################
# End Of File
###################################################################################################