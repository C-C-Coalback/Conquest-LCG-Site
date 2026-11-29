async def the_blinded_princess(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if primary_player.get_number() == game_update_string[1]:
            if planet_pos != og_pla:
                if primary_player.get_ready_given_pos(planet_pos, unit_pos):
                    primary_player.exhaust_given_pos(planet_pos, unit_pos)
                    secondary_player.move_unit_to_planet(og_pla, og_pos, planet_pos)
                    self.delete_reaction()
