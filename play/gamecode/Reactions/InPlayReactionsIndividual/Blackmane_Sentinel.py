async def blackmane_sentinel(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if game_update_string[1] == primary_player.get_number():
            warlord_pla = primary_player.find_warlord_planet()
            if warlord_pla != planet_pos and warlord_pla != -1:
                if primary_player.get_ability_given_pos(planet_pos, unit_pos) == "Blackmane Sentinel":
                    primary_player.move_unit_to_planet(planet_pos, unit_pos, warlord_pla)
                    self.mask_jain_zar_check_reactions(primary_player, secondary_player)
                    self.delete_reaction()
