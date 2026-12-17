from ...Phases import DeployPhase

async def accelerated_gestation(self, name, game_update_string, primary_player, secondary_player, player_owning_card, other_player, card_chosen, planet_pos, unit_pos, attachment_pos):
    if card_chosen.from_magus_harid and card_chosen.name_owner == primary_player.get_name_player():
        if card_chosen.get_card_type() == "Army":
            self.action_object.misc_target_player = int(player_owning_card.get_number())
            self.action_object.misc_target_attachment = (planet_pos, unit_pos, attachment_pos)
            card_name = card_chosen.get_name()
            await self.send_update_message("Accelerated Gestation is deploying a " + card_name)
            card = self.preloaded_find_card(card_name)
            self.card_to_deploy = card
            self.action_object.misc_target_planet = planet_pos
            self.planet_pos_to_deploy = planet_pos
            self.discounts_applied = 0
            hand_dis = primary_player.search_hand_for_discounts(card.get_faction(), card.get_traits())
            hq_dis = primary_player.search_hq_for_discounts(card.get_faction(), card.get_traits(),
                                                            planet_chosen=planet_pos)
            in_play_dis = primary_player.search_all_planets_for_discounts(card.get_traits(), card.get_faction())
            same_planet_dis, same_planet_auto_dis = \
                primary_player.search_same_planet_for_discounts(card.get_faction(), self.planet_pos_to_deploy)
            self.available_discounts = hq_dis + in_play_dis + same_planet_dis + hand_dis
            self.queue_special_damage_begins_sound()
            if self.available_discounts > self.discounts_applied:
                self.stored_mode = self.mode
                self.mode = "DISCOUNT"
                self.planet_aiming_reticle_position = planet_pos
                self.planet_aiming_reticle_active = True
            else:
                await DeployPhase.deploy_card_routine(self, name, self.planet_pos_to_deploy,
                                                      discounts=self.discounts_applied)
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "Stored Magus Harid card is not an army unit.")
