async def beckel_commit(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if game_update_string[1] == primary_player.number:
            if planet_pos == og_pla:
                primary_player.assign_damage_to_pos(planet_pos, unit_pos, 1)
                self.delete_reaction()
