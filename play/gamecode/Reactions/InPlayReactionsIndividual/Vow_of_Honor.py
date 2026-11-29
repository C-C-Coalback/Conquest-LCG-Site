async def vow_of_honor(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if primary_player.get_card_given_pos(planet_pos, unit_pos).valid_target_vow_of_honor:
            primary_player.increase_attack_of_unit_at_pos(planet_pos, unit_pos, 3, expiration="NEXT")
            target_name = primary_player.get_name_given_pos(planet_pos, unit_pos)
            await self.send_update_message(target_name + " got +3 ATK from Vow of Honor")
            if primary_player.resources > 0 and primary_player.search_hand_for_card("Vow of Honor"):
                self.create_reaction("Vow of Honor", primary_player.name_player,
                                     (int(primary_player.number), -1, -1))
            self.delete_reaction()
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target", "Not a valid target for Vow of Honor.")
