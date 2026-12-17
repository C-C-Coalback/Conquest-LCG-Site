async def charging_juggernaut(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if game_update_string[1] == secondary_player.number:
            if self.round_number == planet_pos:
                self.queue_special_damage_begins_sound()
                secondary_player.assign_damage_to_pos(planet_pos, unit_pos, 2, rickety_warbuggy=True)
                self.delete_reaction()
