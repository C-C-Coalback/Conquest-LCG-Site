async def torquemada_coteaz(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if planet_pos == self.action_object.position_of_actioned_card[0]:
        if game_update_string[1] == primary_player.get_number():
            if primary_player.sacrifice_card_in_play(planet_pos, unit_pos):
                warlord_planet, warlord_pos = primary_player.get_location_of_warlord()
                primary_player.increase_attack_of_unit_at_pos(warlord_planet, warlord_pos, 3, expiration="NEXT")
                primary_player.reset_aiming_reticle_in_play(warlord_planet, warlord_pos)
                self.mask_jain_zar_check_actions(primary_player, secondary_player)
                self.action_cleanup()
    else:
        await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                          "Unit is not at the same planet as Torquemada Coteaz.")
